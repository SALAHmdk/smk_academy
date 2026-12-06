import Image from "next/image";
import { COURSE_LOGOS } from "./course-logos";

export function CourseCover({
  label,
  slug,
  size = "md",
  muted = false,
}: {
  label: string;
  slug?: string;
  size?: "sm" | "md";
  muted?: boolean;
}) {
  const logo = slug ? COURSE_LOGOS[slug] : undefined;

  return (
    <div
      aria-hidden="true"
      className="relative grid h-full w-full place-items-center overflow-hidden bg-white"
      style={muted ? { filter: "saturate(0.55)" } : undefined}
    >
      {logo ? (
        <div className="absolute inset-x-[20%] inset-y-[18%]">
          <Image src={logo} alt="" fill unoptimized className="object-contain" />
        </div>
      ) : (
        <span className={`font-bold text-slate-700 ${size === "sm" ? "text-2xl" : "text-4xl"}`}>
          {label || "SMK"}
        </span>
      )}
    </div>
  );
}
