---
status: pending
tags: []
subject: Community Medicine
topic: COMMUNICABLE DISEASES
up: 163
---

# Xeno diagnosis

### **Xenodiagnosis**

**Definition**
[[Lymphatic Filariasis|Xenodiagnosis]] is a specialized diagnostic method used in communicable diseases where a natural vector (usually an insect/arthropod) is employed to detect the presence of a parasite in a human host, particularly when the parasite density is too low to be detected by conventional blood smears.

**Principle**
The technique relies on the **biological amplification** of the parasite within its natural intermediate host (the vector). Even if the parasite count in the human blood is negligible, the vector can ingest the parasite, allowing it to multiply or develop into a visible stage during the incubation period.

**Procedure**
1.  **Selection:** Laboratory-bred, **infection-free** vectors (e.g., mosquitoes) are selected to ensure they are not already carrying the disease.
2.  **Feeding:** These vectors are allowed to feed on the suspected patient (take a blood meal).
3.  **Incubation:** The vectors are kept alive for a specific period (usually **2 weeks**) to allow the parasite to develop within them.
4.  **Examination:** The vectors are dissected and examined microscopically to demonstrate the presence of the infection (e.g., infective larvae).

**Clinical Indications**
*   **Lymphatic Filariasis:** This is the primary indication in the Indian context. It is used when:
    *   Microfilaremia is strongly suspected clinically.
    *   Routine night blood examinations are **repeatedly negative**.
*   **Low Density Infection:** It succeeds in detecting **low-density microfilaraemia** where other standard techniques (like thick blood film) fail.

**Advantages and Limitations**
*   **Advantage:** High sensitivity for detecting latent or low-level infections.
*   **Limitation:** It is a slow process (results take weeks), cumbersome to maintain vector colonies, and generally reserved for research or difficult diagnostic cases rather than routine clinical practice.

**> [!warning] Diagram Alert
> Flowchart depicting the cycle: Uninfected Mosquito -> Feeds on Patient -> 2 Week Incubation -> Dissection of Mosquito -> Identification of Parasite**

**Mnemonic**
**XENO** Diagnosis
*   **X**tra sensitive (for low counts)
*   **E**ats blood (Vector feeds on patient)
*   **N**ext step (when blood smear is negative)
*   **O**bserve after 2 weeks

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
