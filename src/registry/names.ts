// Every shop name in Concordium's Agent Registry. The registry stores only each agent's card URL (its search
// matches URLs and token ids, not names), so this reads every Active agent's card and groups agents by the name
// the card claims. pay_shop uses it to find every agent that uses the shop's name, across the whole registry,
// whatever the model searched for. Read-only; needs no keys.
import { callTool } from './mcp.ts';
import { fetchCard } from '../errand/shop-check.ts';
import { NAME_INDEX_MAX_AGE_MS } from '../errand/guards.ts';

/** One key per shop name, so "The Bottle Shop", "the bottle-shop" and "THE BOTTLE SHOP " collide. */
export const nameKey = (name: unknown) => String(name ?? '').normalize('NFKC').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, '');

export type NameIndex = {
  measured_at: string;
  active_agents: number; // every Active agent in the registry
  cards_read: number; // agents whose card was fetched and parsed
  cards_unreadable: number; // no URL, not public https, timed out, too large or not JSON: no name to impersonate with
  byName: Map<string, string[]>; // nameKey -> token ids
};

const REFRESH_AFTER_MS = 10 * 60_000;

async function build(): Promise<NameIndex> {
  const started = new Date().toISOString();
  const agents: any[] = [];
  let total = Infinity;
  while (agents.length < total) {
    const r: any = await callTool('list_agents', { status: 'Active', limit: 100, offset: agents.length });
    total = r.total;
    if (!r.agents?.length) break;
    agents.push(...r.agents);
  }
  if (agents.length < total) throw new Error(`registry listed ${agents.length} of ${total} agents`);
  const byName = new Map<string, string[]>();
  let read = 0;
  let next = 0;
  // Cards live on many outside hosts; fetchCard allows only public https, 5 s and 256 kB each.
  await Promise.all(Array.from({ length: 24 }, async () => {
    while (next < agents.length) {
      const a = agents[next++];
      if (!a.agent_uri) continue;
      try {
        const card = await fetchCard(a.agent_uri);
        read++;
        const k = nameKey(card?.name);
        if (k) byName.set(k, [...(byName.get(k) ?? []), String(a.token_id)]);
      } catch { /* unreadable card: counted below */ }
    }
  }));
  return { measured_at: started, active_agents: agents.length, cards_read: read, cards_unreadable: agents.length - read, byName };
}

let current: NameIndex | undefined;
let building: Promise<NameIndex> | undefined;

/** The name index, rebuilt when it is older than maxAgeMs (one build at a time). */
export async function nameIndex(maxAgeMs = REFRESH_AFTER_MS): Promise<NameIndex> {
  if (current && Date.now() - Date.parse(current.measured_at) < maxAgeMs) return current;
  building ??= build()
    .then((ix) => (current = ix))
    .finally(() => (building = undefined));
  return building;
}

/** Every Active agent whose card claims this shop name, from an index fresh enough to pay on. */
export async function registryNamesakes(name: string) {
  const ix = await nameIndex(NAME_INDEX_MAX_AGE_MS);
  const { byName, ...stats } = ix;
  return { token_ids: byName.get(nameKey(name)) ?? [], ...stats };
}

/** Keeps the index warm on the server so errands rarely wait for a rebuild. */
export function keepNameIndexFresh() {
  const run = () => nameIndex().catch((err) => console.error('registry name index failed:', err.message));
  setTimeout(run, 45_000);
  setInterval(run, REFRESH_AFTER_MS);
}
