const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

// Dates arrive as "YYYY-MM-DD". We split the string instead of using new Date()
// so time zones can never shift the day.
export function formatDate(iso) {
  if (!iso) return "";
  const [y, m, d] = iso.split("-").map(Number);
  return `${MONTHS[m - 1]} ${d}, ${y}`;
}

export const dayOf = (iso) => String(Number(iso.split("-")[2])).padStart(2, "0");
export const monthOf = (iso) => MONTHS[Number(iso.split("-")[1]) - 1].toUpperCase();

export function todayISO() {
  const d = new Date();
  const pad = (n) => String(n).padStart(2, "0");
  return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
}