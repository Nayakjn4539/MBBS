---
status: pending
tags: []
subject: Community Medicine
topic: COMMUNICABLE DISEASES
up: 162
---

# DEC – Provocative Test

The **DEC Provocative Test** is a diagnostic method used in the epidemiological survey and diagnosis of [[Lymphatic Filariasis]], specifically to overcome the logistical challenges of night blood collection.

### 1. Principle and Rationale
*   **The Problem:** The microfilariae (Mf) of *Wuchereria bancrofti* and *Brugia malayi* (the causative agents of lymphatic filariasis in India) display **[[Lymphatic Filariasis\|Nocturnal Periodicity]]**. This means they are present in the peripheral blood in large numbers only at night, typically between **10 PM and 2 AM**.
*   **The Solution:** Conducting night blood surveys is often inconvenient and operationally difficult for health workers and the community.
*   **The Mechanism:** **Diethylcarbamazine (DEC)** acts as a stimulating agent. When a low dose is administered, it induces the microfilariae to migrate from the deep vascular beds (like the lungs) into the **peripheral circulation** during the **daytime**.

### 2. Procedure
This test allows blood collection during the day.

1.  **Administration:** The individual is given a standard dose of **[[Diethylcarbamazine#Diethylcarbamazine|Diethylcarbamazine]] (DEC)** orally.
    *   **Dose:** **100 mg** of DEC.
2.  **Waiting Period:**
    *   Microfilariae begin to appear/peak in the peripheral blood within **15 minutes**.
    *   The count begins to decrease after **2 hours**.
3.  **Sample Collection:** A thick blood smear is prepared approximately **one hour** after the administration of the drug.
4.  **Examination:** The smear is dehemoglobinized, stained, and examined under a microscope for Microfilariae.

### 3. Comparison with Routine Methods

| Feature | Night Blood Survey (Standard) | DEC Provocative Test |
| :--- | :--- | :--- |
| **Timing** | 8:30 PM to 12 Midnight (Peak 10 PM - 2 AM) | Daytime (Daylight hours) |
| **Drug Required** | None | **100 mg DEC** |
| **Sensitivity** | **Gold Standard** (High Sensitivity) | Lower sensitivity compared to night survey |
| **Convenience** | Low (Intrusive to sleep schedules) | High (Easier field operation) |
| **Use Case** | Routine Epidemiological Assessment | Special surveys where night collection is impossible |

### 4. Advantages and Limitations

**Advantages:**
*   Allows for **daytime screening**, increasing community compliance and participation.
*   Useful in areas where night surveys are unsafe or logistically impossible for health workers.

**Limitations:**
*   **Lower Sensitivity:** It may miss low-density microfilaremia carriers.
*   **Side Effects:** DEC can cause side effects like fever, headache, nausea, or allergic reactions due to the destruction of microfilariae (though usually mild with this single dose).
*   **Contraindications:** Should not be used in areas co-endemic for *Onchocerciasis* or *Loa loa* (risk of severe Mazzotti reaction), though these are not endemic to India.

---
### 💡 Mnemonic for DEC Test
**"D-E-C"**
*   **D**aytime detection (overcomes night periodicity)
*   **E**licits Microfilariae (stimulates them to enter peripheral blood)
*   **C**ent milligrams (100 mg dose)

---

### 5. Clinical & Public Health Relevance
*   **Surveillance:** While the **Thick Film (Night Blood Survey)** remains the most commonly used method for epidemiological assessment, the DEC provocative test is a valuable alternative tool in the [[National Vector Borne Disease Control Program - Malaria\|National Vector Borne Disease Control Programme]] (NVBDCP).
*   **Diagnosis:** It aids in detecting the "carrier state" (Asymptomatic microfilaremia) during the day, who are potent sources of infection for the mosquito vectors.

> [!warning] Diagram Alert
> Flowchart showing the timeline of DEC Provocative Test: Oral DEC 100mg --> Wait 45-60 mins --> Prick finger --> Prepare Thick Smear --> Microscopy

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
