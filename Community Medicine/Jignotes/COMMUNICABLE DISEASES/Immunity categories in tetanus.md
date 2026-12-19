---
status: pending
tags: []
subject: Community Medicine
topic: COMMUNICABLE DISEASES
up: 173
---

# Immunity Categories in Tetanus

In the clinical management of a patient presenting with an injury, determining the [[Microbiology/Jignotes/Cns/Tetanus|Tetanus]] immunity status is the **most critical step** for preventing the disease. Patients are classified into four categories (A, B, C, D) based on their previous immunization history. This classification dictates whether they need a vaccine booster, full immunization, or passive immunity with immunoglobulin.

### The Four Immunity Categories

These categories are defined by the patient's history of receiving the full course of **Tetanus Toxoid (TT)** or booster doses.

*   **Category A:** The patient has had a complete course of toxoid or a booster dose within the **past 5 years**.
*   **Category B:** The patient has had a complete course of toxoid or a booster dose **more than 5 years ago but less than 10 years ago**.
*   **Category C:** The patient has had a complete course of toxoid or a booster dose **more than 10 years ago**.
*   **Category D:** The patient has **not** had a complete course of toxoid, or the immunity status is **unknown**.

---

### Management Based on Immunity Category

The treatment depends not only on the category but also on the **nature of the wound**. Wounds are generally split into two types:
1.  **Clean Wounds:** Less than 6 hours old, clean, non-penetrating, with negligible tissue damage.
2.  **Other Wounds:** Wounds older than 6 hours, contaminated (soil/dust), deep/penetrating, or with significant tissue damage.

> [!warning] Diagram Alert
> Flowchart showing the decision tree for Tetanus Prophylaxis starting with Wound Assessment -> Immunity Category -> Treatment

#### Tetanus Prophylaxis Protocol Table

| Immunity Category | Definition (Last Vaccination) | Clean Wounds (< 6 hours, non-penetrating) | Other Wounds (Dirty, > 6 hours, penetrating) |
| :--- | :--- | :--- | :--- |
| **A** | < 5 Years | **Nothing more required** | **Nothing more required** |
| **B** | 5 – 10 Years | **Toxoid 1 dose** | **Toxoid 1 dose** |
| **C** | > 10 Years | **Toxoid 1 dose** | **Toxoid 1 dose** + [[Tetanus (Role of Soil)\|Human Tetanus Immunoglobulin]] |
| **D** | Unknown / Incomplete | **Complete Course** of Toxoid | **Complete Course** + Human Tetanus Immunoglobulin |

*,,,,*

**Important Clinical Note:**
*   **Surgical Toilet:** Regardless of the immunity category, **ALL** wounds must receive thorough surgical cleaning (surgical toilet) to remove necrotic tissue and foreign bodies.
*   **Antibiotics:** Antibiotics (like Penicillin) are used as an adjunct in "Other Wounds" to kill vegetative bacteria but are **not** a substitute for immunization.

---

### Mnemonic for Memory

To remember the categories and timelines, think of the alphabet grades:

*   **A** = **A**ll Good (Taken recently, < 5 years).
*   **B** = **B**etween (Taken **B**etween 5 and 10 years).
*   **C** = **C**entury ago (Taken ages ago, > 10 years).
*   **D** = **D**on't Know / **D**id not take (Unknown or incomplete).

**For Treatment:**
*   **Category A:** Relax! (Nothing needed).
*   **Category B:** Boost! (Give Toxoid).
*   **Category C:** **C**ombo needed for dirty wounds (Toxoid + Ig).
*   **Category D:** **D**o everything (Full course + Ig for dirty wounds).

---

### Clinical Relevance

*   **Pregnancy:** These categories are vital during antenatal care. If a pregnant woman falls into Category D (unimmunized), she requires 2 doses of [[Tetanus (General and Neonatal)|Tetanus Toxoid]] one month apart to prevent **Neonatal Tetanus**.
*   **Herd Immunity:** Tetanus is unique among vaccine-preventable diseases because **herd immunity does not protect the individual**. Even if everyone else is vaccinated, a non-immune person injured by contaminated soil is at risk. Therefore, individual categorization is essential.
*   **Passive Immunity:** Human Tetanus Immunoglobulin (HTIG) provides immediate, temporary protection and is crucial for Category C and D patients with dirty wounds because the vaccine takes time to produce antibodies.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
