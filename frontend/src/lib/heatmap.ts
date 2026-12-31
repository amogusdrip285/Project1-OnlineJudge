const DAYS = 90
const DAY_MS = 86_400_000
export const STEPS = 4

/** YYYY-MM-DD of today in Vietnam, the zone the API counts days in. */
export const todayInVietnam = () =>
  new Intl.DateTimeFormat('en-CA', { timeZone: 'Asia/Ho_Chi_Minh' }).format(new Date())

export function heatmapDays(activity: { date: string; count: number }[], today: string) {
  const counts = new Map(activity.map((day) => [day.date, day.count]))
  const end = Date.parse(`${today}T00:00:00Z`)
  return Array.from({ length: DAYS }, (_, index) => {
    const time = new Date(end - (DAYS - 1 - index) * DAY_MS)
    const date = time.toISOString().slice(0, 10)
    return { date, count: counts.get(date) ?? 0, weekday: (time.getUTCDay() + 6) % 7 }
  })
}
