from src.database.config import supabase
import bcrypt 

def hash_pass(pwd):
    return bcrypt.hashpw(pwd.encode(), bcrypt.gensalt()).decode()

def check_pass(pwd, hashed):
    return bcrypt.checkpw(pwd.encode(), hashed.encode())


def check_teacher_exists(username):
    # Check for unique username, returns false when username already exists
    response = supabase.table('teachers').select('username').eq('username', username).execute()
    return len(response.data) > 0

def create_teacher(username, password, name):

    data = {"username": username, "password": hash_pass(password),"name": name}
    response = supabase.table("teachers").insert(data).execute()
    return response.data 

def teacher_login(username, password):
    response = supabase.table('teachers').select("*").eq('username', username).execute()
    if response.data:
        teacher = response.data[0]
        if check_pass(password, teacher['password']):
            return teacher
    return None

def get_all_students():
    response = supabase.table('students').select("*").execute()
    return response.data

def create_student(new_name, face_embedding = None, voice_embedding= None):
    data = {'name': new_name, 'face_embedding':face_embedding, "voice_embedding": voice_embedding}
    response = supabase.table('students').insert(data).execute()
    return response.data

def create_subject(subject_code, name, section, teacher_id):
    data = {"subject_code": subject_code, "name": name, "section":section, "teacher_id": teacher_id}
    response = supabase.table("subjects").insert(data).execute()
    return response.data

DEFAULT_SUBJECTS = [
    {"subject_code": "BAS101", "name": "Introduction to Memes", "section": "A"},
    {"subject_code": "BAS102", "name": "Advanced Procrastination", "section": "A"},
    {"subject_code": "BAS103", "name": "Professional Yapping", "section": "A"},
]


def ensure_default_subjects(teacher_id):
    if not teacher_id:
        return
    codes = [s["subject_code"] for s in DEFAULT_SUBJECTS]
    existing = (
        supabase.table("subjects")
        .select("subject_code")
        .eq("teacher_id", teacher_id)
        .in_("subject_code", codes)
        .execute()
    )
    existing_codes = {row["subject_code"] for row in (existing.data or [])}
    missing = [
        {**sub, "teacher_id": teacher_id}
        for sub in DEFAULT_SUBJECTS
        if sub["subject_code"] not in existing_codes
    ]
    if missing:
        try:
            supabase.table("subjects").insert(missing).execute()
        except Exception:
            pass


def get_teacher_subjects(teacher_id):
    ensure_default_subjects(teacher_id)
    response = supabase.table('subjects').select("*, subject_students(count), attendance_log(timestamp)").eq("teacher_id", teacher_id).execute()
    subjects = response.data or []

    for sub in subjects:
        student_counts = sub.get("subject_students") or []
        sub["total_students"] = student_counts[0].get('count', 0) if student_counts else 0
        attendance = sub.get('attendance_log') or []
        unique_sessions = len(set(log['timestamp'] for log in attendance if log.get('timestamp')))
        sub['total_classes'] = unique_sessions

        sub.pop('subject_students', None)
        sub.pop('attendance_log', None)

    return subjects

def enroll_student_to_subject(student_id, subject_id):
    existing = (
        supabase.table('subject_students')
        .select('*')
        .eq('student_id', student_id)
        .eq('subject_id', subject_id)
        .execute()
    )
    if existing.data:
        return existing.data
    data = {'student_id': student_id, 'subject_id': subject_id}
    response = supabase.table('subject_students').insert(data).execute()
    return response.data

def unenroll_student_to_subject(student_id, subject_id):
    response = supabase.table('subject_students').delete().eq('student_id', student_id).eq('subject_id', subject_id).execute()
    return response.data

def get_student_subjects(student_id):
    response = supabase.table('subject_students').select('*, subjects(*)').eq('student_id', student_id).execute()
    return response.data or []


def get_student_attendance(student_id):
    response = supabase.table('attendance_log').select('*, subjects(*)').eq('student_id', student_id).execute()
    return response.data or []


def create_attendance(logs):
    if not logs:
        return []

    deduped = []
    seen = set()
    for entry in logs:
        key = (entry.get('student_id'), entry.get('subject_id'), entry.get('timestamp'))
        if key not in seen:
            seen.add(key)
            deduped.append(entry)

    # Avoid inserting duplicate attendance records for the same subject/timestamp/student
    subject_id = deduped[0].get('subject_id')
    timestamp = deduped[0].get('timestamp')
    if subject_id is not None and timestamp is not None:
        existing = (
            supabase.table('attendance_log')
            .select('student_id')
            .eq('subject_id', subject_id)
            .eq('timestamp', timestamp)
            .execute()
        )
        existing_sids = {row['student_id'] for row in (existing.data or [])}
        deduped = [entry for entry in deduped if entry.get('student_id') not in existing_sids]

    if not deduped:
        return []

    response = supabase.table('attendance_log').insert(deduped).execute()
    return response.data


def get_attendance_for_teacher(teacher_id):
    response = (
        supabase.table('attendance_log')
        .select('*, subjects!inner(name, subject_code, teacher_id)')
        .eq('subjects.teacher_id', teacher_id)
        .execute()
    )
    return response.data or []