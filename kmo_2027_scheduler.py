# -*- coding: utf-8 -*-
"""
2027 중등 KMO 프라이빗노트 단독 실행 스케줄러 (Windows PC / Python Tkinter)
- 기간: 2026-12-22 ~ 2027-11-30 (344일)
- 외부 라이브러리 없이 Python 표준 라이브러리(tkinter)만으로 실행 가능
- PyInstaller로 단일 .exe 빌드 가능 (build_exe.bat 실행)
"""

import csv
import datetime
import json
import os
import sys
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

APP_TITLE = "2027 중등 KMO 프라이빗노트 학습 스케줄러"
START_DATE = datetime.date(2026, 12, 22)
END_DATE = datetime.date(2027, 11, 30)


def get_base_dir():
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


SAVE_FILE = os.path.join(get_base_dir(), "kmo_2027_progress.json")

# 11개 과목, 116개 실제 단원 (영상 통합본 50% 중복 제거 완료)
# 각 단원: (차수, 단원명, 강사, 소강의수, 분, 완료여부)
COURSES_DATA = [
    {
        "id": "k1_alg",
        "name": "1차 대수",
        "phase": "1차",
        "optional": False,
        "color": "#2563EB",
        "units": [
            (1, "1차 맛보기", "정윤호", 9, 87.1, True),
            (2, "집합과 전단사함수", "유지호", 30, 277.3, False),
            (3, "대수적 항등식", "명기범", 27, 62.7, False),
            (4, "수열의 기초", "유지호", 21, 176.3, False),
            (5, "수열의 합", "유지호", 29, 259.8, False),
            (6, "다항식의 근과 계수", "유지호", 23, 185.5, False),
            (7, "점화식", "유지호", 24, 262.1, False),
            (8, "가우스 함수", "명기범", 8, 22.1, False),
            (9, "함수방정식", "명기범", 12, 28.4, False),
            (10, "방정식, 연립방정식", "명기범", 16, 45.5, False),
            (11, "부정방정식", "명기범", 7, 22.2, False),
            (12, "텔레스코핑", "명기범", 11, 24.0, False),
            (13, "부등식의 기초", "유지호", 16, 211.0, False),
            (14, "산술기하 부등식과 코시 부등식", "유지호", 19, 125.0, False),
        ],
    },
    {
        "id": "k1_nt",
        "name": "1차 정수",
        "phase": "1차",
        "optional": False,
        "color": "#059669",
        "units": [
            (1, "정수의 기초", "김기현", 22, 216.2, False),
            (2, "최대공약수와 최소공배수", "김기현", 21, 178.5, False),
            (3, "소수와 합성수", "김기현", 26, 194.0, False),
            (4, "디오판토스 방정식", "김기현", 27, 219.5, False),
            (5, "부정방정식", "김기현", 30, 257.6, False),
            (6, "합동식과 잉여계", "김기현", 23, 195.6, False),
            (7, "여러 가지 정리", "김기현", 31, 279.5, False),
            (8, "가우스 함수와 진법", "김기현", 32, 281.0, False),
        ],
    },
    {
        "id": "k1_geo",
        "name": "1차 기하 (추정)",
        "phase": "1차",
        "optional": False,
        "color": "#D97706",
        "units": [
            (i, f"1차 기하 핵심 단원 {i} (추정)", "미확인", 20, 202.5, False)
            for i in range(1, 9)
        ],
    },
    {
        "id": "k1_comb",
        "name": "1차 조합",
        "phase": "1차",
        "optional": False,
        "color": "#7C3AED",
        "units": [
            (1, "카운팅의 기초 I", "정윤호", 21, 189.6, False),
            (2, "카운팅의 기초 II", "정윤호", 18, 171.3, False),
            (3, "카운팅의 기초 III", "정윤호", 22, 214.1, False),
            (4, "카운팅의 심화", "정윤호", 16, 114.9, False),
            (5, "Case by Case와 일대일 대응", "정윤호", 29, 311.4, False),
            (6, "포함 배제의 원리와 확률", "정윤호", 28, 283.0, False),
            (7, "이항 계수", "명기범", 13, 25.4, False),
            (8, "조합 점화식", "유지호", 22, 299.8, False),
            (9, "특성 방정식", "명기범", 11, 38.6, False),
        ],
    },
    {
        "id": "k2_alg",
        "name": "2차 대수",
        "phase": "2차",
        "optional": False,
        "color": "#1D4ED8",
        "units": [
            (1, "전개와 인수분해", "최지윤", 5, 52.2, False),
            (2, "식 다루기", "최지윤", 13, 133.2, False),
            (3, "부등식의 기초", "유지호", 23, 246.7, False),
            (4, "산술기하 부등식과 코시 부등식", "유지호", 25, 247.8, False),
            (5, "부등식의 기술 I", "최지윤", 10, 149.1, False),
            (6, "부등식의 기술 II", "최지윤", 10, 145.6, False),
            (7, "부등식의 기술 III", "최지윤", 14, 156.2, False),
            (8, "부등식의 기술 IV", "최지윤", 13, 139.5, False),
            (9, "함수방정식의 기초", "최지윤", 13, 139.9, False),
            (10, "함수방정식의 기술 I", "최지윤", 12, 146.4, False),
            (11, "함수방정식의 기술 II", "최지윤", 12, 140.4, False),
            (12, "함수방정식 정리 및 연습", "유지호", 19, 195.6, False),
        ],
    },
    {
        "id": "k2_nt",
        "name": "2차 정수",
        "phase": "2차",
        "optional": False,
        "color": "#047857",
        "units": [
            (1, "정수의 기초", "김기현", 25, 244.1, False),
            (2, "정수의 나누어짐", "박찬우", 20, 190.7, False),
            (3, "합동식과 잉여계", "김기현", 24, 217.8, False),
            (4, "나누어짐에 관한 정리", "박찬우", 26, 167.6, False),
            (5, "정수에 대한 여러가지 함수", "박찬우", 19, 134.3, False),
            (6, "디오판토스 방정식", "박찬우", 22, 170.9, False),
            (7, "부정방정식", "김기현", 20, 160.1, False),
            (8, "부정방정식 연습문제 I", "김기현", 16, 158.1, False),
            (9, "부정방정식 연습문제 II", "프라이빗노트", 20, 242.3, False),
            (10, "정수의 거듭제곱", "박찬우", 13, 128.8, False),
            (11, "정수론의 몇 가지 기술", "박찬우", 20, 144.4, False),
            (12, "바닥함수와 정수의 자릿수", "박찬우", 16, 161.0, False),
        ],
    },
    {
        "id": "k2_geo",
        "name": "2차 기하",
        "phase": "2차",
        "optional": False,
        "color": "#B45309",
        "units": [
            (1, "서술의 기초 GN", "박찬우", 5, 50.2, False),
            (2, "삼각형의 닮음", "서정교", 10, 108.7, False),
            (3, "원의 기초", "서정교", 15, 158.2, False),
            (4, "변환 (대칭, 평행)", "서정교", 15, 184.5, False),
            (5, "변환 (회전, 나선)", "정윤호", 19, 191.5, False),
            (6, "메넬라우스와 체바정리", "박찬우", 15, 173.5, False),
            (7, "메넬라우스와 체바정리 연습", "김기현", 20, 171.3, False),
            (8, "원의 성질 I", "박찬우", 22, 165.6, False),
            (9, "닮음", "박찬우", 18, 139.0, False),
            (10, "조화점열", "박찬우", 20, 148.9, False),
            (11, "오일러 직선과 구점원", "서정교", 19, 197.8, False),
            (12, "공선점과 공점선", "서정교", 15, 248.8, False),
        ],
    },
    {
        "id": "k2_comb",
        "name": "2차 조합",
        "phase": "2차",
        "optional": False,
        "color": "#6D28D9",
        "units": [
            (1, "서술의 기초 AC", "최지윤", 8, 81.0, False),
            (2, "귀납법과 증명", "최지윤", 13, 138.2, False),
            (3, "규칙성과 귀납법", "최지윤", 10, 145.9, False),
            (4, "이항계수와 조합적 항등식", "유지호", 16, 188.6, False),
            (5, "카운팅과 더블카운팅", "최지윤", 13, 131.7, False),
            (6, "그래프", "최지윤", 13, 178.7, False),
            (7, "그래프와 더블카운팅", "최지윤", 11, 125.2, False),
            (8, "간단한 비둘기집의 원리", "유지호", 21, 192.5, False),
            (9, "비둘기집의 원리", "최지윤", 13, 135.3, False),
            (10, "염색 문제", "유지호", 17, 212.1, False),
            (11, "불변량, 단조량", "최지윤", 10, 143.6, False),
            (12, "극단성의 원리", "최지윤", 10, 133.9, False),
        ],
    },
    {
        "id": "k2_prac",
        "name": "실전 문풀 & 서술",
        "phase": "실전",
        "optional": True,
        "color": "#DC2626",
        "units": [
            (1, "연습문제 Set 1", "정윤호", 20, 144.4, False),
            (2, "연습문제 Set 2", "최지윤", 12, 134.8, False),
            (3, "연습문제 Set 3", "정윤호", 11, 132.3, False),
            (4, "연습문제 Set 4", "유지호", 7, 84.6, False),
            (5, "연습문제 Set 5", "김기현", 8, 83.6, False),
            (6, "연습문제 Set 6", "정윤호", 6, 57.3, False),
            (7, "연습문제 Set 7", "정윤호", 4, 49.5, False),
            (8, "연습문제 Set 8", "정윤호", 4, 56.7, False),
            (9, "연습문제 Set 9", "정윤호", 4, 36.9, False),
            (10, "연습문제 Set 10", "정윤호", 8, 99.0, False),
        ],
    },
    {
        "id": "k_adv_th",
        "name": "심화 이론 (금상)",
        "phase": "심화",
        "optional": True,
        "color": "#0F766E",
        "units": [
            (1, "부등식 심화정리 I", "유지호", 12, 156.0, False),
            (2, "부등식 심화정리 II", "유지호", 14, 167.7, False),
            (3, "코시부등식", "프라이빗노트", 16, 235.0, False),
            (4, "함수방정식", "프라이빗노트", 28, 184.4, False),
            (5, "원의 성질 II", "박찬우", 11, 144.6, False),
            (6, "원의 성질 III", "박찬우", 17, 151.4, False),
            (7, "원의 성질 IV", "박찬우", 16, 130.2, False),
            (8, "계산 기하학", "박찬우", 9, 123.8, False),
            (9, "곱셈함수", "유지호", 16, 199.2, False),
            (10, "고등 정수론 I", "프라이빗노트", 30, 197.3, False),
            (11, "고등 정수론 II", "프라이빗노트", 30, 299.3, False),
        ],
    },
    {
        "id": "k_adv_pr",
        "name": "심화 문풀 (금상)",
        "phase": "심화",
        "optional": True,
        "color": "#BE123C",
        "units": [
            (1, "문제풀이 A1", "프라이빗노트", 12, 143.4, False),
            (2, "문제풀이 C1", "프라이빗노트", 12, 120.8, False),
            (3, "문제풀이 G1", "프라이빗노트", 12, 139.4, False),
            (4, "문제풀이 N1", "프라이빗노트", 12, 97.8, False),
            (5, "문제풀이 A2", "프라이빗노트", 12, 91.2, False),
            (6, "문제풀이 C2", "프라이빗노트", 12, 84.9, False),
            (7, "문제풀이 G2", "프라이빗노트", 12, 79.9, False),
            (8, "문제풀이 N2", "프라이빗노트", 12, 78.7, False),
        ],
    },
]

DEFAULT_EXAMS = [
    {"name": "1학기 중간고사", "start": "2027-04-12", "end": "2027-04-25"},
    {"name": "1학기 기말고사", "start": "2027-06-21", "end": "2027-07-04"},
    {"name": "2학기 중간고사", "start": "2027-09-27", "end": "2027-10-10"},
    {"name": "2학기 기말고사", "start": "2027-11-15", "end": "2027-11-28"},
]


def default_state():
    return {
        "speed": 1.2,
        "prep_ratio": 0.7,
        "review_ratio": 0.5,
        "vacation_weight": 1.5,
        "include_optional": {
            "k2_prac": True,
            "k_adv_th": True,
            "k_adv_pr": True,
        },
        "exams": [dict(e) for e in DEFAULT_EXAMS],
        "checks": {},
        "memos": {},
    }


def is_vacation_day(d: datetime.date) -> bool:
    if d.year == 2026 and d.month == 12:
        return True
    if d.year == 2027 and d.month in (1, 2, 8):
        return True
    return False


def parse_date(s: str) -> datetime.date:
    return datetime.date.fromisoformat(s)


def build_schedule(state: dict):
    exams = []
    for ex in state["exams"]:
        try:
            s = parse_date(ex["start"])
            e = parse_date(ex["end"])
            if s <= e:
                exams.append((ex["name"], s, e))
        except ValueError:
            continue

    days = []
    cur = START_DATE
    while cur <= END_DATE:
        ds = cur.isoformat()
        exam_name = None
        for ename, es, ee in exams:
            if es <= cur <= ee:
                exam_name = ename
                break

        if exam_name:
            day_type = "exam"
            weight = 0.0
        elif cur.weekday() == 6:
            day_type = "rest"
            weight = 0.0
        else:
            day_type = "vacation" if is_vacation_day(cur) else "term"
            weight = state["vacation_weight"] if day_type == "vacation" else 1.0

        days.append(
            {
                "date": cur,
                "date_str": ds,
                "type": day_type,
                "exam_name": exam_name,
                "weight": weight,
                "tasks": [],
                "video_min": 0.0,
            }
        )
        cur += datetime.timedelta(days=1)

    study_days = [d for d in days if d["type"] in ("vacation", "term")]
    total_weight = sum(d["weight"] for d in study_days)

    active_units = []
    for course in COURSES_DATA:
        if course["optional"] and not state["include_optional"].get(course["id"], True):
            continue
        for ch, title, teacher, subs, mins, done in course["units"]:
            if done:
                continue
            active_units.append(
                {
                    "course_id": course["id"],
                    "course_name": course["name"],
                    "phase": course["phase"],
                    "color": course["color"],
                    "ch": ch,
                    "title": title,
                    "teacher": teacher,
                    "subs": subs,
                    "mins": mins,
                }
            )

    total_video_min = sum(u["mins"] for u in active_units)
    if total_weight <= 0 or total_video_min <= 0:
        return {d["date_str"]: d for d in days}, {}, {"total_video_min": 0, "study_days": 0}

    base_min_per_weight = total_video_min / total_weight
    day_idx = 0
    day_used = 0.0
    unit_dates = {}

    for u in active_units:
        rem_min = u["mins"]
        sub_cursor = 1
        total_subs = u["subs"]
        part_no = 1
        unit_key = (u["course_id"], u["ch"])

        while rem_min > 0.5 and day_idx < len(study_days):
            d = study_days[day_idx]
            cap = d["weight"] * base_min_per_weight
            avail = cap - day_used

            if avail < 25.0 and day_used > 0 and day_idx + 1 < len(study_days):
                day_idx += 1
                day_used = 0.0
                continue

            if day_idx == len(study_days) - 1:
                alloc_min = rem_min
            else:
                alloc_min = rem_min if rem_min <= avail + 22.0 else avail

            ratio = alloc_min / u["mins"]
            if abs(rem_min - alloc_min) < 0.5:
                sub_end = total_subs
                is_last_part = True
            else:
                sub_count = max(1, round(total_subs * ratio))
                sub_end = min(total_subs - 1, sub_cursor + sub_count - 1)
                if sub_end < sub_cursor:
                    sub_end = sub_cursor
                is_last_part = False

            sub_range = f"{sub_cursor}~{sub_end}강" if total_subs > 1 else "1강"
            part_label = f"전량 ({sub_range})" if (part_no == 1 and is_last_part) else f"Part {part_no} ({sub_range})"
            task_id = f"{u['course_id']}_{u['ch']}_p{part_no}"

            d["tasks"].append(
                {
                    "task_id": task_id,
                    "course_id": u["course_id"],
                    "course_name": u["course_name"],
                    "phase": u["phase"],
                    "color": u["color"],
                    "ch": u["ch"],
                    "title": u["title"],
                    "teacher": u["teacher"],
                    "part_label": part_label,
                    "video_min": round(alloc_min, 1),
                }
            )
            d["video_min"] = round(d["video_min"] + alloc_min, 1)

            if unit_key not in unit_dates:
                unit_dates[unit_key] = [d["date_str"], d["date_str"]]
            else:
                unit_dates[unit_key][1] = d["date_str"]

            rem_min -= alloc_min
            day_used += alloc_min
            sub_cursor = sub_end + 1
            part_no += 1

            if rem_min > 0.5 or day_used >= cap - 15.0:
                if day_idx + 1 < len(study_days):
                    day_idx += 1
                    day_used = 0.0

    def course_end_date(cid):
        dates = [v[1] for (c, _), v in unit_dates.items() if c == cid]
        return max(dates) if dates else "-"

    summary = {
        "total_video_min": round(total_video_min, 1),
        "study_days": len(study_days),
        "vacation_days": sum(1 for d in study_days if d["type"] == "vacation"),
        "term_days": sum(1 for d in study_days if d["type"] == "term"),
        "exam_days": sum(1 for d in days if d["type"] == "exam"),
        "rest_days": sum(1 for d in days if d["type"] == "rest"),
        "term_avg_video": round(base_min_per_weight, 1),
        "vac_avg_video": round(base_min_per_weight * state["vacation_weight"], 1),
        "k1_end": course_end_date("k1_comb"),
        "k2_end": course_end_date("k2_comb"),
        "all_end": study_days[-1]["date_str"] if study_days else "-",
    }
    return {d["date_str"]: d for d in days}, unit_dates, summary


class KMOSchedulerApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1060, 700)
        self.configure(bg="#F8FAFC")

        self.state_data = self.load_state()
        self.schedule_map = {}
        self.unit_dates = {}
        self.summary = {}

        self.current_ym = (2026, 12)
        self.selected_date = START_DATE.isoformat()

        self._setup_styles()
        self._build_ui()
        self.recalculate_and_refresh()

    def _setup_styles(self):
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TNotebook", background="#F8FAFC", borderwidth=0)
        style.configure("TNotebook.Tab", padding=(14, 8), font=("Malgun Gothic", 10, "bold"))
        style.configure("Treeview", rowheight=26, font=("Malgun Gothic", 9))
        style.configure("Treeview.Heading", font=("Malgun Gothic", 9, "bold"))

    def load_state(self):
        st = default_state()
        if os.path.exists(SAVE_FILE):
            try:
                with open(SAVE_FILE, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                for k in st:
                    if k in loaded:
                        st[k] = loaded[k]
            except Exception:
                pass
        return st

    def save_state(self):
        try:
            with open(SAVE_FILE, "w", encoding="utf-8") as f:
                json.dump(self.state_data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            messagebox.showerror("저장 오류", f"진행 상태 저장 실패: {e}")

    def calc_total_study_min(self, video_min: float) -> float:
        spd = self.state_data["speed"]
        return video_min * self.state_data["prep_ratio"] + (video_min / spd) + video_min * self.state_data["review_ratio"]

    def _build_ui(self):
        top = tk.Frame(self, bg="#0F172A", padx=16, pady=12)
        top.pack(fill="x")
        tk.Label(
            top,
            text="2027 중등 KMO 프라이빗노트 학습 스케줄러 (2026.12.22 ~ 2027.11.30)",
            fg="#FFFFFF", bg="#0F172A", font=("Malgun Gothic", 13, "bold"),
        ).pack(anchor="w")
        self.banner_lbl = tk.Label(top, text="", fg="#CBD5E1", bg="#0F172A", font=("Malgun Gothic", 9))
        self.banner_lbl.pack(anchor="w", pady=(4, 0))

        self.nb = ttk.Notebook(self)
        self.nb.pack(fill="both", expand=True, padx=10, pady=10)

        self.tab_cal = tk.Frame(self.nb, bg="#F8FAFC")
        self.tab_courses = tk.Frame(self.nb, bg="#F8FAFC")
        self.tab_monthly = tk.Frame(self.nb, bg="#F8FAFC")
        self.tab_settings = tk.Frame(self.nb, bg="#F8FAFC")

        self.nb.add(self.tab_cal, text="  월간 스케줄러  ")
        self.nb.add(self.tab_courses, text="  과목·단원별 진도표  ")
        self.nb.add(self.tab_monthly, text="  월별 요약표  ")
        self.nb.add(self.tab_settings, text="  시험기간 & 설정  ")

        self._build_cal_tab()
        self._build_courses_tab()
        self._build_monthly_tab()
        self._build_settings_tab()

    def _build_cal_tab(self):
        paned = tk.PanedWindow(self.tab_cal, orient="horizontal", bg="#E2E8F0", sashwidth=6)
        paned.pack(fill="both", expand=True)

        left = tk.Frame(paned, bg="#FFFFFF", padx=10, pady=10)
        paned.add(left, minsize=620)
        nav = tk.Frame(left, bg="#FFFFFF")
        nav.pack(fill="x", pady=(0, 8))
        tk.Button(nav, text="◀ 이전달", command=self.prev_month, width=9).pack(side="left")
        self.ym_label = tk.Label(nav, text="", font=("Malgun Gothic", 13, "bold"), bg="#FFFFFF")
        self.ym_label.pack(side="left", expand=True)
        tk.Button(nav, text="다음달 ▶", command=self.next_month, width=9).pack(side="right")

        legend = tk.Frame(left, bg="#FFFFFF")
        legend.pack(fill="x", pady=(0, 6))
        for txt, bg in [("방학(1.5x)", "#EFF6FF"), ("학기(1.0x)", "#FFFFFF"), ("내신시험", "#FEF2F2"), ("일요휴식", "#F1F5F9"), ("완료", "#DCFCE7")]:
            tk.Label(legend, text=f" {txt} ", bg=bg, relief="solid", bd=1, font=("Malgun Gothic", 8)).pack(side="left", padx=3)

        self.cal_grid = tk.Frame(left, bg="#CBD5E1")
        self.cal_grid.pack(fill="both", expand=True)

        right = tk.Frame(paned, bg="#FFFFFF", padx=12, pady=10)
        paned.add(right, minsize=400)
        self.detail_header = tk.Label(right, text="", font=("Malgun Gothic", 12, "bold"), bg="#FFFFFF", anchor="w")
        self.detail_header.pack(fill="x")
        self.detail_sub = tk.Label(right, text="", font=("Malgun Gothic", 9), fg="#475569", bg="#FFFFFF", anchor="w")
        self.detail_sub.pack(fill="x", pady=(2, 8))

        canvas_wrap = tk.Frame(right, bg="#F8FAFC", relief="solid", bd=1)
        canvas_wrap.pack(fill="both", expand=True)
        self.task_canvas = tk.Canvas(canvas_wrap, bg="#F8FAFC", highlightthickness=0)
        sb = ttk.Scrollbar(canvas_wrap, orient="vertical", command=self.task_canvas.yview)
        self.task_inner = tk.Frame(self.task_canvas, bg="#F8FAFC")
        self.task_inner.bind("<Configure>", lambda e: self.task_canvas.configure(scrollregion=self.task_canvas.bbox("all")))
        self.task_canvas.create_window((0, 0), window=self.task_inner, anchor="nw")
        self.task_canvas.configure(yscrollcommand=sb.set)
        self.task_canvas.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

        tk.Label(right, text="일일 학습 메모 / 오답 기록", font=("Malgun Gothic", 9, "bold"), bg="#FFFFFF").pack(anchor="w", pady=(10, 2))
        self.memo_text = tk.Text(right, height=4, font=("Malgun Gothic", 9), relief="solid", bd=1)
        self.memo_text.pack(fill="x")
        tk.Button(right, text="메모 저장", command=self.save_current_memo, bg="#1E293B", fg="#FFFFFF").pack(anchor="e", pady=(4, 0))

    def prev_month(self):
        y, m = self.current_ym
        if (y, m) == (2026, 12):
            return
        self.current_ym = (y - 1, 12) if m == 1 else (y, m - 1)
        self.render_calendar()

    def next_month(self):
        y, m = self.current_ym
        if (y, m) == (2027, 11):
            return
        self.current_ym = (y + 1, 1) if m == 12 else (y, m + 1)
        self.render_calendar()

    def is_day_completed(self, day_obj) -> bool:
        if not day_obj["tasks"]:
            return False
        for t in day_obj["tasks"]:
            chk = self.state_data["checks"].get(t["task_id"], {})
            if not (chk.get("prep") and chk.get("watch") and chk.get("review")):
                return False
        return True

    def render_calendar(self):
        for w in self.cal_grid.winfo_children():
            w.destroy()
        y, m = self.current_ym
        self.ym_label.config(text=f"{y}년 {m}월")

        for col, dname in enumerate(["월", "화", "수", "목", "금", "토", "일"]):
            fg = "#DC2626" if col == 6 else ("#2563EB" if col == 5 else "#0F172A")
            tk.Label(self.cal_grid, text=dname, bg="#E2E8F0", fg=fg, font=("Malgun Gothic", 9, "bold"), pady=4).grid(row=0, column=col, sticky="nsew", padx=1, pady=1)
            self.cal_grid.grid_columnconfigure(col, weight=1, uniform="cal")

        first_day = datetime.date(y, m, 1)
        next_m = datetime.date(y + (1 if m == 12 else 0), 1 if m == 12 else m + 1, 1)
        num_days = (next_m - first_day).days
        row, col = 1, first_day.weekday()
        for day_num in range(1, num_days + 1):
            d = datetime.date(y, m, day_num)
            ds = d.isoformat()
            info = self.schedule_map.get(ds)
            if info is None:
                bg, body = "#F8FAFC", ""
            elif info["type"] == "exam":
                bg, body = "#FEF2F2", f"[내신]\n{info['exam_name']}"
            elif info["type"] == "rest":
                bg, body = "#F1F5F9", "휴식·보충"
            else:
                bg = "#DCFCE7" if self.is_day_completed(info) else ("#EFF6FF" if info["type"] == "vacation" else "#FFFFFF")
                if info["tasks"]:
                    first_t = info["tasks"][0]
                    extra = f"\n외 {len(info['tasks'])-1}건" if len(info["tasks"]) > 1 else ""
                    body = f"{first_t['course_name']}\n{first_t['ch']}강 ({info['video_min']:.0f}분){extra}"
                else:
                    body = "여유일"

            cell = tk.Frame(self.cal_grid, bg=bg, highlightbackground="#2563EB" if ds == self.selected_date else "#CBD5E1", highlightthickness=2 if ds == self.selected_date else 0)
            cell.grid(row=row, column=col, sticky="nsew", padx=1, pady=1)
            self.cal_grid.grid_rowconfigure(row, weight=1, uniform="calrow")
            fg_num = "#DC2626" if col == 6 else ("#2563EB" if col == 5 else "#0F172A")
            lbl_num = tk.Label(cell, text=str(day_num), bg=bg, fg=fg_num, font=("Malgun Gothic", 9, "bold"), anchor="nw")
            lbl_num.pack(fill="x", padx=4, pady=(2, 0))
            lbl_body = tk.Label(cell, text=body, bg=bg, fg="#334155", font=("Malgun Gothic", 8), justify="left", anchor="nw")
            lbl_body.pack(fill="both", expand=True, padx=4, pady=(0, 2))
            if info is not None:
                for widget in (cell, lbl_num, lbl_body):
                    widget.bind("<Button-1>", lambda e, date_str=ds: self.select_date(date_str))
            col += 1
            if col == 7:
                col = 0
                row += 1

    def select_date(self, date_str: str):
        self.selected_date = date_str
        self.render_calendar()
        self.render_day_detail()

    def render_day_detail(self):
        for w in self.task_inner.winfo_children():
            w.destroy()
        info = self.schedule_map.get(self.selected_date)
        if not info:
            self.detail_header.config(text=f"{self.selected_date} (일정 범위 외)")
            self.detail_sub.config(text="")
            return
        wd_kr = ["월", "화", "수", "목", "금", "토", "일"][info["date"].weekday()]
        type_kr = {"vacation": "방학 집중학습 (1.5x)", "term": "학기중 학습 (1.0x)", "exam": f"내신 시험기간 ({info['exam_name']})", "rest": "주간 휴식 및 미진 보충일"}[info["type"]]
        self.detail_header.config(text=f"{self.selected_date} ({wd_kr}) — {type_kr}")

        if info["type"] in ("vacation", "term") and info["tasks"]:
            tot_study = self.calc_total_study_min(info["video_min"])
            self.detail_sub.config(text=f"순수 인강 {info['video_min']:.0f}분  |  선풀이+수강({self.state_data['speed']}x)+복습 예상 {tot_study/60:.1f}시간")
            for t in info["tasks"]:
                card = tk.Frame(self.task_inner, bg="#FFFFFF", relief="solid", bd=1, padx=10, pady=8)
                card.pack(fill="x", padx=6, pady=5)
                tk.Label(card, text=f"[{t['course_name']}] {t['ch']}강. {t['title']}", font=("Malgun Gothic", 10, "bold"), fg=t["color"], bg="#FFFFFF", anchor="w").pack(fill="x")
                t_study = self.calc_total_study_min(t["video_min"])
                tk.Label(card, text=f"강사: {t['teacher']}  |  범위: {t['part_label']}  |  인강 {t['video_min']:.0f}분 (총 {t_study/60:.1f}h)", font=("Malgun Gothic", 8), fg="#475569", bg="#FFFFFF", anchor="w").pack(fill="x", pady=(2, 6))
                chk_row = tk.Frame(card, bg="#FFFFFF")
                chk_row.pack(fill="x")
                saved_chk = self.state_data["checks"].get(t["task_id"], {})
                for key, label in [("prep", "1. 선풀이"), ("watch", "2. 인강수강"), ("review", "3. 오답정리")]:
                    var = tk.BooleanVar(value=saved_chk.get(key, False))
                    tk.Checkbutton(chk_row, text=label, variable=var, bg="#FFFFFF", font=("Malgun Gothic", 9), command=lambda tid=t["task_id"], k=key, v=var: self.toggle_check(tid, k, v.get())).pack(side="left", padx=(0, 10))
        elif info["type"] == "exam":
            self.detail_sub.config(text="KMO 진도 자동 중단 — 학교 내신 전 과목 집중 기간")
            tk.Label(self.task_inner, text=f"• {info['exam_name']} 대비 기간입니다.\n• 교과서, 프린트, 기출 문제 풀이에 집중하세요.", bg="#FEF2F2", fg="#991B1B", justify="left", padx=12, pady=12, font=("Malgun Gothic", 9)).pack(fill="x", padx=8, pady=8)
        else:
            self.detail_sub.config(text="정규 진도 없음 — 휴식 또는 주간 밀린 오답 보충")
            tk.Label(self.task_inner, text="• 주 6일 학습 후 1일 휴식일입니다.\n• 미완료된 선풀이·오답정리가 있으면 보충하세요.", bg="#F1F5F9", fg="#334155", justify="left", padx=12, pady=12, font=("Malgun Gothic", 9)).pack(fill="x", padx=8, pady=8)

        self.memo_text.delete("1.0", "end")
        self.memo_text.insert("1.0", self.state_data["memos"].get(self.selected_date, ""))

    def toggle_check(self, task_id: str, key: str, val: bool):
        if task_id not in self.state_data["checks"]:
            self.state_data["checks"][task_id] = {"prep": False, "watch": False, "review": False}
        self.state_data["checks"][task_id][key] = val
        self.save_state()
        self.render_calendar()
        self.render_courses_tab()
        self.render_monthly_tab()

    def save_current_memo(self):
        txt = self.memo_text.get("1.0", "end").strip()
        if txt:
            self.state_data["memos"][self.selected_date] = txt
        elif self.selected_date in self.state_data["memos"]:
            del self.state_data["memos"][self.selected_date]
        self.save_state()
        messagebox.showinfo("저장 완료", f"{self.selected_date} 메모가 저장되었습니다.")

    def _build_courses_tab(self):
        cols = ("course", "ch", "title", "teacher", "subs", "mins", "period", "status")
        self.course_tree = ttk.Treeview(self.tab_courses, columns=cols, show="headings")
        for cid, htxt, w in [("course", "과목", 130), ("ch", "차수", 55), ("title", "단원명", 260), ("teacher", "강사", 90), ("subs", "소강의", 65), ("mins", "인강시간", 85), ("period", "배정 기간", 175), ("status", "상태", 90)]:
            self.course_tree.heading(cid, text=htxt)
            self.course_tree.column(cid, width=w, anchor="center" if cid != "title" else "w")
        sb = ttk.Scrollbar(self.tab_courses, orient="vertical", command=self.course_tree.yview)
        self.course_tree.configure(yscrollcommand=sb.set)
        self.course_tree.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

    def render_courses_tab(self):
        for item in self.course_tree.get_children():
            self.course_tree.delete(item)
        unit_tasks = {}
        for d in self.schedule_map.values():
            for t in d["tasks"]:
                unit_tasks.setdefault((t["course_id"], t["ch"]), []).append(t["task_id"])
        for course in COURSES_DATA:
            active = not (course["optional"] and not self.state_data["include_optional"].get(course["id"], True))
            for ch, title, teacher, subs, mins, done in course["units"]:
                key = (course["id"], ch)
                if done:
                    period, status = "기수강 완료", "완료 (100%)"
                elif not active:
                    period, status = "제외됨", "미포함"
                else:
                    dates = self.unit_dates.get(key)
                    period = f"{dates[0]} ~ {dates[1]}" if dates else "-"
                    tids = unit_tasks.get(key, [])
                    done_cnt = sum(1 for tid in tids if all(self.state_data["checks"].get(tid, {}).get(k, False) for k in ("prep", "watch", "review")))
                    status = f"{done_cnt}/{len(tids)} 파트" if tids else "-"
                h, m = divmod(int(round(mins)), 60)
                self.course_tree.insert("", "end", values=(course["name"], f"{ch}강", title, teacher, f"{subs}강", f"{h}h {m:02d}m", period, status))

    def _build_monthly_tab(self):
        cols = ("ym", "study_days", "exam_days", "rest_days", "video_h", "total_h", "done_rate")
        self.month_tree = ttk.Treeview(self.tab_monthly, columns=cols, show="headings")
        for cid, htxt, w in [("ym", "연월", 110), ("study_days", "학습일", 90), ("exam_days", "내신시험일", 100), ("rest_days", "휴식일", 90), ("video_h", "배정 순수인강", 130), ("total_h", "예·복습 포함 총시간", 160), ("done_rate", "완료율", 120)]:
            self.month_tree.heading(cid, text=htxt)
            self.month_tree.column(cid, width=w, anchor="center")
        self.month_tree.pack(fill="both", expand=True)

    def render_monthly_tab(self):
        for item in self.month_tree.get_children():
            self.month_tree.delete(item)
        buckets = {}
        for ds, info in sorted(self.schedule_map.items()):
            b = buckets.setdefault(ds[:7], {"study": 0, "exam": 0, "rest": 0, "vmin": 0.0, "tasks": 0, "done": 0})
            if info["type"] in ("vacation", "term"):
                b["study"] += 1
            elif info["type"] == "exam":
                b["exam"] += 1
            else:
                b["rest"] += 1
            b["vmin"] += info["video_min"]
            for t in info["tasks"]:
                b["tasks"] += 1
                chk = self.state_data["checks"].get(t["task_id"], {})
                if chk.get("prep") and chk.get("watch") and chk.get("review"):
                    b["done"] += 1
        for ym, b in sorted(buckets.items()):
            tot_h = self.calc_total_study_min(b["vmin"]) / 60.0
            rate = f"{(b['done']/b['tasks']*100):.1f}%" if b["tasks"] else "-"
            self.month_tree.insert("", "end", values=(ym, f"{b['study']}일", f"{b['exam']}일", f"{b['rest']}일", f"{b['vmin']/60.0:.1f}시간", f"{tot_h:.1f}시간", rate))

    def _build_settings_tab(self):
        wrap = tk.Frame(self.tab_settings, bg="#F8FAFC", padx=16, pady=12)
        wrap.pack(fill="both", expand=True)

        left = tk.LabelFrame(wrap, text="학습 시간 & 선택 강좌 설정", bg="#FFFFFF", padx=12, pady=10, font=("Malgun Gothic", 10, "bold"))
        left.pack(side="left", fill="y", padx=(0, 12))
        tk.Label(left, text="인강 재생 배속:", bg="#FFFFFF").grid(row=0, column=0, sticky="w", pady=4)
        self.speed_var = tk.DoubleVar(value=self.state_data["speed"])
        ttk.Combobox(left, textvariable=self.speed_var, values=[1.0, 1.2, 1.4], state="readonly", width=10).grid(row=0, column=1, sticky="w")
        tk.Label(left, text="방학 가중치 (학기=1.0):", bg="#FFFFFF").grid(row=1, column=0, sticky="w", pady=4)
        self.vac_var = tk.DoubleVar(value=self.state_data["vacation_weight"])
        ttk.Combobox(left, textvariable=self.vac_var, values=[1.2, 1.5, 1.7, 2.0], state="readonly", width=10).grid(row=1, column=1, sticky="w")
        tk.Label(left, text="선풀이 비율 (인강 대비):", bg="#FFFFFF").grid(row=2, column=0, sticky="w", pady=4)
        self.prep_var = tk.DoubleVar(value=self.state_data["prep_ratio"])
        ttk.Combobox(left, textvariable=self.prep_var, values=[0.5, 0.7, 1.0], state="readonly", width=10).grid(row=2, column=1, sticky="w")
        tk.Label(left, text="복습 비율 (인강 대비):", bg="#FFFFFF").grid(row=3, column=0, sticky="w", pady=4)
        self.rev_var = tk.DoubleVar(value=self.state_data["review_ratio"])
        ttk.Combobox(left, textvariable=self.rev_var, values=[0.3, 0.5, 0.7], state="readonly", width=10).grid(row=3, column=1, sticky="w")
        tk.Label(left, text="\n선택 심화 강좌 포함 여부:", bg="#FFFFFF", font=("Malgun Gothic", 9, "bold")).grid(row=4, column=0, columnspan=2, sticky="w")
        self.opt_vars = {}
        for idx, (cid, lbl) in enumerate([("k2_prac", "실전 문풀 & 서술 (10강)"), ("k_adv_th", "심화 이론 금상 (11강)"), ("k_adv_pr", "심화 문풀 금상 (8강)")], start=5):
            v = tk.BooleanVar(value=self.state_data["include_optional"].get(cid, True))
            self.opt_vars[cid] = v
            tk.Checkbutton(left, text=lbl, variable=v, bg="#FFFFFF").grid(row=idx, column=0, columnspan=2, sticky="w")

        tk.Button(left, text="설정 적용 및 일정 재계산", command=self.apply_settings, bg="#2563EB", fg="#FFFFFF", pady=6).grid(row=9, column=0, columnspan=2, sticky="ew", pady=(14, 6))
        tk.Button(left, text="엑셀용 CSV 내보내기", command=self.export_csv, pady=5).grid(row=10, column=0, columnspan=2, sticky="ew", pady=3)
        tk.Button(left, text="JSON 백업 내보내기", command=self.export_json, pady=5).grid(row=11, column=0, columnspan=2, sticky="ew", pady=3)
        tk.Button(left, text="JSON 백업 불러오기", command=self.import_json, pady=5).grid(row=12, column=0, columnspan=2, sticky="ew", pady=3)

        right = tk.LabelFrame(wrap, text="내신 시험기간 설정 (해당 기간은 내신 공부 전용)", bg="#FFFFFF", padx=12, pady=10, font=("Malgun Gothic", 10, "bold"))
        right.pack(side="left", fill="both", expand=True)
        self.exam_tree = ttk.Treeview(right, columns=("name", "start", "end"), show="headings", height=8)
        for cid, htxt, w in [("name", "시험명", 180), ("start", "시작일 (YYYY-MM-DD)", 150), ("end", "종료일 (YYYY-MM-DD)", 150)]:
            self.exam_tree.heading(cid, text=htxt)
            self.exam_tree.column(cid, width=w, anchor="center")
        self.exam_tree.pack(fill="x", pady=(0, 10))
        form = tk.Frame(right, bg="#FFFFFF")
        form.pack(fill="x")
        tk.Label(form, text="시험명", bg="#FFFFFF").grid(row=0, column=0, padx=4)
        tk.Label(form, text="시작일", bg="#FFFFFF").grid(row=0, column=1, padx=4)
        tk.Label(form, text="종료일", bg="#FFFFFF").grid(row=0, column=2, padx=4)
        self.ex_name, self.ex_start, self.ex_end = tk.Entry(form, width=18), tk.Entry(form, width=14), tk.Entry(form, width=14)
        self.ex_name.grid(row=1, column=0, padx=4)
        self.ex_start.grid(row=1, column=1, padx=4)
        self.ex_end.grid(row=1, column=2, padx=4)
        tk.Button(form, text="추가", command=self.add_exam, bg="#059669", fg="#FFFFFF", width=8).grid(row=1, column=3, padx=4)
        tk.Button(form, text="선택 삭제", command=self.del_exam, bg="#DC2626", fg="#FFFFFF", width=9).grid(row=1, column=4, padx=4)
        self.render_exam_list()

    def render_exam_list(self):
        for item in self.exam_tree.get_children():
            self.exam_tree.delete(item)
        for idx, ex in enumerate(self.state_data["exams"]):
            self.exam_tree.insert("", "end", iid=str(idx), values=(ex["name"], ex["start"], ex["end"]))

    def add_exam(self):
        name, s, e = self.ex_name.get().strip() or "내신 시험", self.ex_start.get().strip(), self.ex_end.get().strip()
        try:
            if parse_date(s) > parse_date(e):
                raise ValueError
        except ValueError:
            messagebox.showerror("입력 오류", "날짜를 YYYY-MM-DD 형식으로 올바르게 입력하세요.")
            return
        self.state_data["exams"].append({"name": name, "start": s, "end": e})
        self.ex_name.delete(0, "end"); self.ex_start.delete(0, "end"); self.ex_end.delete(0, "end")
        self.render_exam_list(); self.save_state(); self.recalculate_and_refresh()

    def del_exam(self):
        sel = self.exam_tree.selection()
        if not sel:
            return
        self.state_data["exams"].pop(int(sel[0]))
        self.render_exam_list(); self.save_state(); self.recalculate_and_refresh()

    def apply_settings(self):
        self.state_data["speed"] = float(self.speed_var.get())
        self.state_data["vacation_weight"] = float(self.vac_var.get())
        self.state_data["prep_ratio"] = float(self.prep_var.get())
        self.state_data["review_ratio"] = float(self.rev_var.get())
        for cid, v in self.opt_vars.items():
            self.state_data["include_optional"][cid] = bool(v.get())
        self.save_state(); self.recalculate_and_refresh()
        messagebox.showinfo("적용 완료", "일정이 자동으로 재분배되었습니다.")

    def recalculate_and_refresh(self):
        self.schedule_map, self.unit_dates, self.summary = build_schedule(self.state_data)
        s = self.summary
        term_tot = self.calc_total_study_min(s["term_avg_video"]) / 60.0
        vac_tot = self.calc_total_study_min(s["vac_avg_video"]) / 60.0
        self.banner_lbl.config(text=f"순수 인강 {s['total_video_min']/60:.1f}h  |  가용 학습일 {s['study_days']}일(방학 {s['vacation_days']}·학기 {s['term_days']})  |  일평균(예·복습 포함): 학기 {term_tot:.1f}h / 방학 {vac_tot:.1f}h  |  1차 완료: {s['k1_end']}  ·  2차 4과목 완료: {s['k2_end']}")
        self.render_calendar(); self.render_day_detail(); self.render_courses_tab(); self.render_monthly_tab()

    def export_csv(self):
        path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV 파일", "*.csv")], initialfile="KMO_2027_일일학습계획.csv")
        if not path:
            return
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.writer(f)
            writer.writerow(["날짜", "구분", "과목", "차수", "단원명", "강사", "배정범위", "순수인강(분)", "예상총학습(시간)", "선풀이", "수강", "오답정리", "메모"])
            for ds, info in sorted(self.schedule_map.items()):
                memo = self.state_data["memos"].get(ds, "")
                if info["tasks"]:
                    for t in info["tasks"]:
                        chk = self.state_data["checks"].get(t["task_id"], {})
                        writer.writerow([ds, info["type"], t["course_name"], f"{t['ch']}강", t["title"], t["teacher"], t["part_label"], t["video_min"], round(self.calc_total_study_min(t["video_min"]) / 60.0, 2), "O" if chk.get("prep") else "", "O" if chk.get("watch") else "", "O" if chk.get("review") else "", memo])
                else:
                    writer.writerow([ds, info["type"], info["exam_name"] if info["type"] == "exam" else "휴식/보충", "", "", "", "", 0, 0, "", "", "", memo])
        messagebox.showinfo("내보내기 완료", f"CSV 파일이 저장되었습니다:\n{path}")

    def export_json(self):
        path = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON 파일", "*.json")], initialfile="kmo_2027_backup.json")
        if not path:
            return
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.state_data, f, ensure_ascii=False, indent=2)
        messagebox.showinfo("백업 완료", f"백업 파일이 저장되었습니다:\n{path}")

    def import_json(self):
        path = filedialog.askopenfilename(filetypes=[("JSON 파일", "*.json")])
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                loaded = json.load(f)
            st = default_state()
            for k in st:
                if k in loaded:
                    st[k] = loaded[k]
            self.state_data = st
            self.save_state(); self.render_exam_list(); self.recalculate_and_refresh()
            messagebox.showinfo("복원 완료", "백업 데이터를 불러왔습니다.")
        except Exception as e:
            messagebox.showerror("복원 오류", f"파일을 읽을 수 없습니다: {e}")


if __name__ == "__main__":
    app = KMOSchedulerApp()
    app.mainloop()
