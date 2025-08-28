import streamlit as st
import pandas as pd
import math
import io

# ---------- Grouping Strategies ----------
def uniform_distribution(df, total_groups):
    buckets = [[] for _ in range(total_groups)]
    branch_size = df['branch'].value_counts().to_dict()

    # Sort branches by number of students (largest first)
    sorted_branches = sorted(branch_size.items(), key=lambda x: x[1], reverse=True)

    g_index = 0
    for branch, _ in sorted_branches:
        students = df[df['branch'] == branch].to_dict('records')
        for person in students:
            buckets[g_index].append(person)
            if len(buckets[g_index]) >= math.ceil(len(df) / total_groups):
                g_index = (g_index + 1) % total_groups

    return buckets


def round_robin_distribution(df, total_groups):
    buckets = [[] for _ in range(total_groups)]
    branch_list = df['branch'].unique()

    # Separate branch-wise student records
    students_by_branch = {b: df[df['branch'] == b].to_dict('records') for b in branch_list}

    max_size = math.ceil(len(df) / total_groups)

    for g in range(total_groups):
        count = 0
        while count < max_size and any(students_by_branch.values()):
            for b in branch_list:
                if students_by_branch[b] and count < max_size:
                    record = students_by_branch[b].pop(0)
                    buckets[g].append(record)
                    count += 1
    return buckets


def sequential_distribution(df, total_groups):
    buckets = [[] for _ in range(total_groups)]
    index = 0
    for _, row in df.iterrows():
        buckets[index % total_groups].append(row.to_dict())
        index += 1
    return buckets


# ---------- Streamlit UI ----------
st.title("🎓 Student Allocation Tool")
st.write("Upload the student list and divide them into groups using different methods.")

file = st.file_uploader("📤 Upload Excel file", type=["xlsx"])
total_groups = st.number_input("Enter number of groups", min_value=1, step=1)
method = st.selectbox("Select grouping method", 
                      ["Uniform Distribution", 
                       "Round Robin Distribution", 
                       "Sequential Distribution"])

if file and total_groups > 0:
    data = pd.read_excel(file)

    # Normalize column headers
    data.columns = data.columns.str.strip().str.lower()

    must_have = {'roll', 'name', 'gmail', 'branch'}
    if not must_have.issubset(set(data.columns)):
        st.error(f"⚠️ File must include these columns: {must_have}. Found: {list(data.columns)}")
        st.stop()

    # --- Apply method ---
    if method.startswith("Uniform"):
        grouped = uniform_distribution(data, total_groups)
    elif method.startswith("Round Robin"):
        grouped = round_robin_distribution(data, total_groups)
    else:
        grouped = sequential_distribution(data, total_groups)

    # Show groups & prepare Excel
    final_frames = []
    for idx, grp in enumerate(grouped, 1):
        st.subheader(f"🟢 Group {idx}")
        grp_df = pd.DataFrame(grp)
        st.dataframe(grp_df)
        grp_df["Assigned Group"] = f"Group {idx}"
        final_frames.append(grp_df)

    result_df = pd.concat(final_frames, ignore_index=True)

    # Download option
    mem_buffer = io.BytesIO()
    with pd.ExcelWriter(mem_buffer, engine="xlsxwriter") as writer:
        result_df.to_excel(writer, index=False, sheet_name="Student Groups")

    st.download_button("⬇️ Download Excel File", 
                       data=mem_buffer.getvalue(), 
                       file_name="student_groups.xlsx",
                       mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
