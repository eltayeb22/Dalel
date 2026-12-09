"use client";

import { useLanguage } from "@/context/LanguageContext";
import { useStudent } from "@/context/StudentContext";

interface DalelMascotProps {
  variant?: "hero" | "compact";
  className?: string;
}

export default function DalelMascot({ variant = "hero", className = "" }: DalelMascotProps) {
  const { lang, dir } = useLanguage();
  const { student, health } = useStudent();

  const isAr = lang === "ar";
  const isRtl = dir === "rtl";
  const hasRecord = student.completed_courses.length > 0;
  const gradCredits = health?.total_graduation_credits ?? 140;

  const advisorPillText = isAr ? "دليل · المرشد الذكي" : "Dalel AI Advisor";
  const gpaPillLabel = isAr ? "فحص المعدل" : "GPA Check";
  const gpaPillValue = hasRecord ? student.current_gpa.toFixed(3) : "4.000";
  const creditsPillText = hasRecord
    ? isAr
      ? `${student.total_completed_credits} / ${gradCredits} ساعة`
      : `${student.total_completed_credits} / ${gradCredits} Credits`
    : isAr
      ? `${gradCredits} ساعة · مطابق للائحة`
      : `${gradCredits} Credits · Bylaw Ready`;

  if (variant === "compact") {
    return (
      <div
        className={`group inline-flex items-center gap-4 rounded-2xl border border-rule bg-paper/90 px-4 py-3 shadow-sm transition-all duration-300 hover:border-cobalt/60 ${className}`}
      >
        <div className="relative h-16 w-16 shrink-0 animate-dalel-float">
          <DalelIllustration compact />
        </div>
        <div className="min-w-0">
          <div className="flex flex-wrap items-center gap-2">
            <span className="inline-flex items-center gap-1.5 rounded-full border border-emerald-500/30 bg-emerald-500/10 px-2.5 py-0.5 text-[11px] font-semibold text-emerald-500 dark:text-emerald-400">
              <span className="h-1.5 w-1.5 animate-pulse rounded-full bg-emerald-400" />
              <span>{advisorPillText}</span>
            </span>
            <span className="stat-pill text-[11px] font-semibold text-ink">
              <span className="text-muted">{gpaPillLabel}</span>
              <span className="text-cobalt">{gpaPillValue}</span>
            </span>
          </div>
          <p className="mt-1.5 text-xs leading-5 text-muted">
            {isAr
              ? "جاهز لفحص المتطلبات السابقة، حساب المعدل، وتخطيط الفصل القادم."
              : "Ready to verify prerequisites, simulate GPA, and plan your next term."}
          </p>
        </div>
      </div>
    );
  }

  return (
    <div
      className={`group relative flex items-center justify-center overflow-hidden rounded-2xl border border-rule bg-paper/80 px-6 py-8 backdrop-blur-sm transition-colors duration-300 hover:border-cobalt/50 ${className}`}
    >
      {/* Subtle 3D radial ambient glow behind Dalel */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-0 bg-[radial-gradient(circle_at_50%_45%,rgba(56,189,248,0.14),transparent_62%)] dark:bg-[radial-gradient(circle_at_50%_45%,rgba(34,211,238,0.16),transparent_62%)]"
      />
      <div
        aria-hidden="true"
        className="pointer-events-none absolute -bottom-10 inset-x-12 h-24 rounded-full bg-amber-400/10 blur-2xl"
      />

      {/* Top-Start Floating Pill: Dalel AI Advisor */}
      <div
        className={`absolute top-4 z-10 inline-flex items-center gap-2 rounded-full border border-rule bg-surface/95 px-3 py-1.5 text-xs font-semibold text-ink shadow-md backdrop-blur-md transition-transform duration-300 group-hover:-translate-y-0.5 ${
          isRtl ? "right-4" : "left-4"
        }`}
      >
        <span className="h-2 w-2 animate-pulse rounded-full bg-emerald-400 shadow-[0_0_8px_rgba(52,211,153,0.8)]" />
        <span>{advisorPillText}</span>
      </div>

      {/* Top-End Floating Pill: GPA Check */}
      <div
        className={`absolute top-4 z-10 inline-flex items-center gap-2 rounded-full border border-rule bg-surface/95 px-3 py-1.5 text-xs font-semibold shadow-md backdrop-blur-md transition-transform duration-300 group-hover:-translate-y-0.5 ${
          isRtl ? "left-4" : "right-4"
        }`}
      >
        <span className="h-2 w-2 rounded-full bg-cyan-400" />
        <span className="text-muted">{gpaPillLabel}</span>
        <span className="font-mono font-bold tabular-nums text-cobalt">{gpaPillValue}</span>
      </div>

      {/* Main 3D Stylized Dalel Character */}
      <div className="relative z-0 mt-5 mb-4 w-56 transition-transform duration-500 ease-out group-hover:-translate-y-1.5 group-hover:scale-[1.02] sm:w-64">
        <div className="animate-dalel-float">
          <DalelIllustration />
        </div>
      </div>

      {/* Bottom Floating Pill: Credit / Bylaw Status */}
      <div
        className={`absolute bottom-4 z-10 inline-flex items-center gap-2 rounded-full border border-rule bg-surface/95 px-3.5 py-1.5 text-xs font-semibold shadow-md backdrop-blur-md transition-transform duration-300 group-hover:translate-y-0.5 ${
          isRtl ? "left-4" : "right-4"
        }`}
      >
        <span className="h-2 w-2 rounded-full bg-amber-400" />
        <span className="font-mono tabular-nums text-ink">{creditsPillText}</span>
      </div>
    </div>
  );
}

function DalelIllustration({ compact = false }: { compact?: boolean }) {
  return (
    <svg
      viewBox="0 0 260 260"
      fill="none"
      xmlns="http://www.w3.org/2000/svg"
      role="img"
      aria-label="Dalel — Friendly university computer science student mascot"
      className="h-auto w-full drop-shadow-[0_18px_28px_rgba(0,0,0,0.28)]"
    >
      <defs>
        <radialGradient id="dalelSkin" cx="42%" cy="35%" r="65%">
          <stop offset="0%" stopColor="#FAD6B8" />
          <stop offset="65%" stopColor="#EBB48A" />
          <stop offset="100%" stopColor="#C98A5B" />
        </radialGradient>
        <linearGradient id="dalelHair" x1="60" y1="32" x2="190" y2="120" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stopColor="#2B3242" />
          <stop offset="100%" stopColor="#141821" />
        </linearGradient>
        <linearGradient id="dalelHoodie" x1="65" y1="138" x2="195" y2="246" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stopColor="#2563EB" />
          <stop offset="55%" stopColor="#1D4ED8" />
          <stop offset="100%" stopColor="#1E3A8A" />
        </linearGradient>
        <linearGradient id="dalelHoodCollar" x1="80" y1="138" x2="180" y2="175" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stopColor="#3B82F6" />
          <stop offset="100%" stopColor="#1E40AF" />
        </linearGradient>
        <linearGradient id="dalelLaptop" x1="64" y1="184" x2="196" y2="244" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stopColor="#272D38" />
          <stop offset="100%" stopColor="#11151C" />
        </linearGradient>
        <linearGradient id="dalelLens" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stopColor="#38BDF8" stopOpacity="0.28" />
          <stop offset="100%" stopColor="#0EA5E9" stopOpacity="0.06" />
        </linearGradient>
        <linearGradient id="dalelGlow" x1="115" y1="200" x2="145" y2="230" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stopColor="#22D3EE" />
          <stop offset="100%" stopColor="#FBBF24" />
        </linearGradient>
      </defs>

      {/* Soft ground shadow */}
      {!compact && <ellipse cx="130" cy="246" rx="74" ry="9" fill="#000000" fillOpacity="0.24" />}

      {/* Hoodie torso */}
      <path
        d="M58 232C58 182 82 152 130 152C178 152 202 182 202 232C202 239 196 244 188 244H72C64 244 58 239 58 232Z"
        fill="url(#dalelHoodie)"
      />
      {/* Subtle hoodie shading */}
      <path
        d="M130 152C178 152 202 182 202 232C202 239 196 244 188 244H130V152Z"
        fill="#0F172A"
        fillOpacity="0.14"
      />

      {/* Hoodie collar / hood folds */}
      <path
        d="M84 156C94 142 112 138 130 138C148 138 166 142 176 156C166 168 148 174 130 174C112 174 94 168 84 156Z"
        fill="url(#dalelHoodCollar)"
      />
      {/* Drawstrings */}
      <path d="M112 169V191" stroke="#E0F2FE" strokeWidth="3.2" strokeLinecap="round" />
      <path d="M148 169V191" stroke="#E0F2FE" strokeWidth="3.2" strokeLinecap="round" />
      <circle cx="112" cy="193" r="2.6" fill="#38BDF8" />
      <circle cx="148" cy="193" r="2.6" fill="#38BDF8" />

      {/* Neck */}
      <rect x="116" y="128" width="28" height="24" rx="12" fill="#DDA074" />

      {/* Ears */}
      <circle cx="78" cy="96" r="11" fill="#E3A579" />
      <circle cx="182" cy="96" r="11" fill="#D59568" />

      {/* Head */}
      <rect x="80" y="44" width="100" height="96" rx="46" fill="url(#dalelSkin)" />

      {/* Styled Hair */}
      <path
        d="M78 86C76 56 97 34 130 34C163 34 184 54 182 86C174 71 162 63 146 62C134 61 124 68 112 69C98 70 86 76 78 86Z"
        fill="url(#dalelHair)"
      />
      <path
        d="M110 38C124 27 148 28 162 40C150 42 135 45 120 45C114 45 110 42 110 38Z"
        fill="#334155"
        fillOpacity="0.6"
      />

      {/* Eyebrows */}
      <path d="M97 79C102 76 111 76 116 79" stroke="#232936" strokeWidth="3.2" strokeLinecap="round" />
      <path d="M144 79C149 76 158 76 163 79" stroke="#232936" strokeWidth="3.2" strokeLinecap="round" />

      {/* Eyes */}
      <ellipse cx="107" cy="94" rx="5.5" ry="6.5" fill="#181C24" />
      <ellipse cx="153" cy="94" rx="5.5" ry="6.5" fill="#181C24" />
      <circle cx="109" cy="91.5" r="2" fill="#FFFFFF" />
      <circle cx="155" cy="91.5" r="2" fill="#FFFFFF" />

      {/* Round Glasses */}
      <circle cx="107" cy="94" r="17" fill="url(#dalelLens)" stroke="#E2E8F0" strokeWidth="3.2" />
      <circle cx="153" cy="94" r="17" fill="url(#dalelLens)" stroke="#E2E8F0" strokeWidth="3.2" />
      <path d="M124 94C127 91 133 91 136 94" stroke="#E2E8F0" strokeWidth="3" strokeLinecap="round" />
      <path d="M81 92L90 94" stroke="#E2E8F0" strokeWidth="2.8" strokeLinecap="round" />
      <path d="M170 94L179 92" stroke="#E2E8F0" strokeWidth="2.8" strokeLinecap="round" />

      {/* Cheek warmth */}
      <ellipse cx="94" cy="109" rx="7" ry="4" fill="#F43F5E" fillOpacity="0.16" />
      <ellipse cx="166" cy="109" rx="7" ry="4" fill="#F43F5E" fillOpacity="0.16" />

      {/* Friendly Smile */}
      <path
        d="M117 115C122 122 138 122 143 115"
        stroke="#7C3F23"
        strokeWidth="3.4"
        strokeLinecap="round"
      />

      {/* Sleek Laptop / Notebook held in front */}
      <rect
        x="66"
        y="186"
        width="128"
        height="58"
        rx="10"
        fill="url(#dalelLaptop)"
        stroke="#3B4252"
        strokeWidth="2"
      />
      {/* Laptop Glowing Emblem */}
      <circle cx="130" cy="215" r="11" fill="url(#dalelGlow)" fillOpacity="0.22" />
      <path
        d="M124 215L128.5 219.5L136.5 210.5"
        stroke="#38BDF8"
        strokeWidth="2.8"
        strokeLinecap="round"
        strokeLinejoin="round"
      />

      {/* Hands holding laptop */}
      <ellipse cx="78" cy="208" rx="9" ry="7" fill="#EBB48A" />
      <ellipse cx="182" cy="208" rx="9" ry="7" fill="#DDA074" />
    </svg>
  );
}
