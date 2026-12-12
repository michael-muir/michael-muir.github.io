// Category order used for the filter buttons and for grouping the work grid
export const CATEGORY_ORDER = ['VFX', 'Real-Time', 'Generative AI', 'Design', 'Code', 'Product Management'] as const;

type P = { data: { category: string; order: number; year: number } };
export function sortProjects<T extends P>(list: T[]): T[] {
  const rank = (c: string) => CATEGORY_ORDER.indexOf(c as (typeof CATEGORY_ORDER)[number]);
  return [...list].sort(
    (a, b) => rank(a.data.category) - rank(b.data.category) || a.data.order - b.data.order || b.data.year - a.data.year,
  );
}
