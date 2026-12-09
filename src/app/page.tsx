"use client";

import Link from "next/link";
import { ArrowLeft, ArrowRight } from "lucide-react";
import DalelMascot from "@/components/DalelMascot";
import { useLanguage } from "@/context/LanguageContext";
import { useStudent } from "@/context/StudentContext";

export default function LandingPage() {
  const { dir, t } = useLanguage();
  const { health, student } = useStudent();
  const totalCourses = health?.courses_loaded ?? 58;
  const gradCredits = health?.total_graduation_credits ?? 140;
  const ForwardArrow = dir === "rtl" ? ArrowLeft : ArrowRight;

  return (
    <main className="bg-surface text-ink">
      {/* Hero Section */}
      <section className="relative overflow-hidden border-b border-rule bg-surface bg-hero-grid">
        <div
          aria-hidden="true"
          className="pointer-events-none absolute inset-0 bg-[radial-gradient(ellipse_at_top,transparent_40%,rgb(var(--color-surface))_100%)]"
        />
        <div className="relative mx-auto max-w-6xl px-6 py-16 md:py-24">
          <div className="grid grid-cols-1 items-center gap-12 lg:grid-cols-12">
            <div className="lg:col-span-7">
              <div className="mb-5 inline-flex items-center gap-2 rounded-full border border-rule bg-paper/90 px-3 py-1 text-xs font-medium text-muted backdrop-blur-sm">
                <span className="h-1.5 w-1.5 rounded-full bg-cyan-400" />
                <span className="font-mono tabular-nums text-ink">{t.landing.ledgerCode}</span>
              </div>

              <h1 className="font-display heading-accent-glow text-4xl font-bold leading-[1.14] tracking-tight text-ink sm:text-5xl md:text-[54px]">
                {t.landing.heroTitle}
              </h1>
              <p className="mt-6 max-w-2xl text-base leading-8 text-muted md:text-lg">
                {t.landing.heroSubtitle}
              </p>

              <div className="mt-9 flex flex-wrap items-center gap-4">
                <Link
                  href="/transcript"
                  className="inline-flex items-center gap-2 bg-ink px-6 py-3 text-sm font-semibold text-on-ink transition-colors hover:bg-ink/90"
                >
                  {t.landing.ctaTranscript}
                  <ForwardArrow className="h-4 w-4" />
                </Link>
                <Link
                  href="/advisor"
                  className="inline-flex items-center gap-2 border border-ink bg-surface/80 px-6 py-3 text-sm font-semibold text-ink backdrop-blur-sm transition-colors hover:bg-paper"
                >
                  {t.landing.ctaAdvisor}
                </Link>
              </div>
            </div>

            {/* Dalel Student Mascot + Architectural Reference Ledger */}
            <div className="flex flex-col gap-5 lg:col-span-5">
              <DalelMascot variant="hero" />

              <div className="rounded-xl border border-rule bg-paper/95 p-6 backdrop-blur-sm">
                <div className="flex items-center justify-between border-b border-rule pb-3.5">
                  <span className="font-display text-sm font-bold text-ink">
                    {t.landing.ledgerTitle}
                  </span>
                  <span className="stat-pill text-[11px] text-muted">{t.landing.ledgerCode}</span>
                </div>

                <dl className="mt-3 divide-y divide-rule text-sm">
                  <div className="flex items-center justify-between py-2.5">
                    <dt className="text-muted">{t.landing.gradCreditsLabel}</dt>
                    <dd className="stat-pill text-xs font-semibold text-ink">
                      {gradCredits} {t.common.credits}
                    </dd>
                  </div>
                  <div className="flex items-center justify-between py-2.5">
                    <dt className="text-muted">{t.landing.normalLoadLabel}</dt>
                    <dd className="stat-pill text-xs font-semibold text-ink">
                      {t.landing.normalLoadValue}
                    </dd>
                  </div>
                  <div className="flex items-center justify-between py-2.5">
                    <dt className="text-muted">{t.landing.probationMaxLabel}</dt>
                    <dd className="stat-pill text-xs font-semibold text-ink">
                      {t.landing.probationMaxValue}
                    </dd>
                  </div>
                  <div className="flex items-center justify-between py-2.5">
                    <dt className="text-muted">{t.landing.honorsLoadLabel}</dt>
                    <dd className="stat-pill text-xs font-semibold text-ink">
                      {t.landing.honorsLoadValue}
                    </dd>
                  </div>
                  <div className="flex items-center justify-between py-2.5">
                    <dt className="text-muted">{t.landing.honorsRuleLabel}</dt>
                    <dd className="stat-pill text-xs font-semibold text-ink">
                      {t.landing.honorsRuleValue}
                    </dd>
                  </div>
                  <div className="flex items-center justify-between pt-2.5">
                    <dt className="text-muted">{t.landing.currentRecordLabel}</dt>
                    <dd className="stat-pill border-cobalt/40 text-xs font-semibold text-cobalt">
                      {student.completed_courses.length > 0
                        ? `${student.total_completed_credits} ${t.common.credits} · ${student.current_gpa.toFixed(4)}`
                        : t.landing.readyToEnter}
                    </dd>
                  </div>
                </dl>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Metrics Strip */}
      <section className="border-b border-rule bg-paper">
        <div
          className={`mx-auto grid max-w-6xl grid-cols-2 divide-y divide-rule px-6 md:grid-cols-4 md:divide-x md:divide-y-0 ${
            dir === "rtl" ? "md:divide-x-reverse" : ""
          }`}
        >
          <div className="py-8 md:pe-8">
            <div className="inline-flex items-baseline gap-2">
              <span className="font-mono text-3xl font-semibold tabular-nums text-ink">
                {gradCredits}
              </span>
              <span className="rounded-full border border-rule bg-surface px-2 py-0.5 font-mono text-[10px] font-medium text-muted">
                CR
              </span>
            </div>
            <div className="mt-1.5 text-sm text-muted">{t.landing.metricsGradCredits}</div>
          </div>
          <div className="py-8 md:px-8">
            <div className="inline-flex items-baseline gap-2">
              <span className="font-mono text-3xl font-semibold tabular-nums text-ink">
                {totalCourses}
              </span>
              <span className="rounded-full border border-rule bg-surface px-2 py-0.5 font-mono text-[10px] font-medium text-muted">
                MOD
              </span>
            </div>
            <div className="mt-1.5 text-sm text-muted">{t.landing.metricsCourses}</div>
          </div>
          <div className="py-8 md:px-8">
            <div className="inline-flex items-baseline gap-2">
              <span className="font-mono text-3xl font-semibold tabular-nums text-ink">4.000</span>
              <span className="rounded-full border border-cobalt/30 bg-surface px-2 py-0.5 font-mono text-[10px] font-medium text-cobalt">
                GPA
              </span>
            </div>
            <div className="mt-1.5 text-sm text-muted">{t.landing.metricsScale}</div>
          </div>
          <div className="py-8 md:ps-8">
            <div className="inline-flex items-baseline gap-2">
              <span className="font-mono text-3xl font-semibold tabular-nums text-ink">100%</span>
              <span className="rounded-full border border-emerald-500/30 bg-surface px-2 py-0.5 font-mono text-[10px] font-medium text-success">
                OK
              </span>
            </div>
            <div className="mt-1.5 text-sm text-muted">{t.landing.metricsDeterministic}</div>
          </div>
        </div>
      </section>

      {/* Dedicated Pages Directory */}
      <section className="mx-auto max-w-6xl px-6 py-20 md:py-24">
        <div className="max-w-2xl">
          <h2 className="font-display text-2xl font-bold tracking-tight text-ink md:text-3xl">
            {t.landing.sectionsTitle}
          </h2>
          <p className="mt-3 text-base leading-7 text-muted">{t.landing.sectionsSubtitle}</p>
        </div>

        <div className="mt-12 divide-y divide-rule border-t border-rule">
          {t.landing.sections.map((item) => (
            <div
              key={item.href}
              className="grid grid-cols-1 items-baseline gap-4 py-8 md:grid-cols-12 md:gap-8"
            >
              <div className="font-mono text-sm text-muted md:col-span-1">{item.index}</div>
              <div className="md:col-span-3">
                <h3 className="text-lg font-bold text-ink">{item.title}</h3>
              </div>
              <div className="md:col-span-6">
                <p className="text-sm leading-7 text-muted">{item.summary}</p>
              </div>
              <div className="md:col-span-2 md:text-end">
                <Link
                  href={item.href}
                  className="inline-flex items-center gap-1.5 text-sm font-semibold text-cobalt hover:underline"
                >
                  {item.action}
                  <ForwardArrow className="h-3.5 w-3.5" />
                </Link>
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* How It Works */}
      <section className="border-t border-rule bg-paper">
        <div className="mx-auto max-w-6xl px-6 py-20">
          <h2 className="text-2xl font-extrabold tracking-tight text-ink md:text-3xl">
            {t.landing.howTitle}
          </h2>
          <div className="mt-12 grid grid-cols-1 gap-10 md:grid-cols-3">
            {t.landing.steps.map((item) => (
              <div key={item.step} className="border-t border-ink pt-5">
                <div className="font-mono text-xs text-muted">0{item.step}</div>
                <h3 className="mt-3 text-base font-bold text-ink">{item.title}</h3>
                <p className="mt-2.5 text-sm leading-7 text-muted">{item.body}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Final Call to Action */}
      <section className="border-t border-rule bg-surface">
        <div className="mx-auto flex max-w-6xl flex-col items-start justify-between gap-6 px-6 py-16 md:flex-row md:items-center">
          <div>
            <h2 className="text-2xl font-extrabold text-ink">{t.landing.finalTitle}</h2>
            <p className="mt-2 text-sm text-muted">{t.landing.finalSubtitle}</p>
          </div>
          <div className="flex flex-wrap gap-3">
            <Link
              href="/transcript"
              className="inline-flex items-center gap-2 bg-ink px-6 py-3 text-sm font-semibold text-on-ink transition-colors hover:bg-ink/90"
            >
              {t.landing.finalTranscript}
              <ForwardArrow className="h-4 w-4" />
            </Link>
            <Link
              href="/catalog"
              className="inline-flex items-center gap-2 border border-rule px-6 py-3 text-sm font-semibold text-ink transition-colors hover:border-ink"
            >
              {t.landing.finalCatalog}
            </Link>
          </div>
        </div>
      </section>
    </main>
  );
}
