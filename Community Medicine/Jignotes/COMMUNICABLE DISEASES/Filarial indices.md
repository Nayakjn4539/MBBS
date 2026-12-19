---
status: pending
tags: []
subject: Community Medicine
topic: COMMUNICABLE DISEASES
up: 115
---

# Filarial Indices

Filarial indices are quantitative measurements used to assess the prevalence, transmission intensity, and the effectiveness of control programs for [[Lymphatic Filariasis]] in a community. These indices are derived from epidemiological surveys which include mass blood surveys, clinical surveys, and entomological surveys.

### 1. Parasitological Parameters
These are considered the most important indices for assessing the burden of infection in the community. They are usually calculated based on **Night Blood Surveys** using a thick film of **20 cu. mm** of capillary blood.

**A. Microfilaria Rate (MF Rate)**
*   **Definition:** The percentage of persons showing [[Lymphatic Filariasis\|Microfilariae]] (Mf) in their peripheral blood in the sample population.
*   **Formula:**
    $$\frac{\text{Number of persons positive for Microfilaria}}{\text{Total number of persons examined}} \times 100$$
*   **Significance:** It indicates the **prevalence of infection** in the community.
*   **Grading Endemicity:**
    *   **Low endemicity:** < 1%.
    *   **Note:** The target for elimination of Lymphatic Filariasis is to bring the MF rate to **<1%**.

**B. Filarial Endemicity Rate**
*   **Definition:** The percentage of persons examined showing Microfilariae in their blood **OR** clinical disease manifestations (like lymphedema/hydrocele) **OR** both.
*   **Formula:**
    $$\frac{\text{No. of persons with Mf or Disease or Both}}{\text{Total number of persons examined}} \times 100$$
*   **Significance:** It indicates the total **prevalence of the disease** (clinical + subclinical) in the community.

**C. Microfilarial Density (Intensity of Infection)**
*   **Definition:** The number of Microfilariae per unit volume (20 cu. mm) of blood in samples from *individual persons*.
*   **Significance:** It indicates the **intensity of infection** in an individual.

**D. Average Infestation Rate**
*   **Definition:** The average number of Microfilariae per **positive** slide.
*   **Formula:**
    $$\frac{\text{Total count of Microfilariae found}}{\text{Total number of POSITIVE slides}}$$
*   **Significance:** It indicates the **prevalence of microfilaremia** density in the infected population.

---

### 2. Clinical Parameters
These indices measure the visible burden of the disease.
*   **Incidence of Acute Manifestations:** Measures new cases of adenolymphangitis (ADL), epididymo-orchitis, etc.
*   **Prevalence of Chronic Manifestations:** Measures the existing load of lymphedema, [[Elephantiasis]], hydrocele, and chyluria in the community.
*   **Disease Rate:** The number of persons showing clinical signs of filariasis per 100 persons examined.

---

### 3. Entomological Parameters
These measure the vector status (mosquitoes) and transmission potential.

| Index | Definition/Significance |
| :--- | :--- |
| **Vector Density** | Number of mosquitoes per **10 man-hour catch**. Indicates vector abundance. |
| **Infection Rate** | Percentage of mosquitoes positive for **ANY** stage of the filarial parasite. |
| **Infectivity Rate** | Percentage of mosquitoes positive for **Infective Stage III larvae** (L3). This confirms active transmission is possible. |
| **Annual Biting Rate** | Used for the assessment of transmission intensity. |

---

### **Mnemonic**
To remember the 4 main Parasitological Indices: **"M-E-D-A"**

*   **M** - **M**icrofilaria Rate (Infection prevalence)
*   **E** - **E**ndemicity Rate (Total Disease prevalence)
*   **D** - **D**ensity (Intensity in individual)
*   **A** - **A**verage Infestation Rate (Intensity in positives)

---

### **Clinical Relevance**
*   **Assessment of Control Programs:** These indices are vital for monitoring the [[National Vector Borne Disease Control Program - Malaria\|National Vector Borne Disease Control Programme]] (NVBDCP). For example, a reduction in the **Microfilaria Rate** is a key indicator that Mass Drug Administration (MDA) is working.
*   **Target for Elimination:** The WHO and national programs aim to reduce the Microfilaria Rate to **less than 1%** and ensure children aged 1–10 years are free from infection.
*   **Explosiveness:** Unlike indices for plague or malaria, filariasis indices do not usually indicate an impending "explosive" epidemic because the life cycle is long (15+ years) and the parasite does not multiply in the vector.

> [!warning] Diagram Alert
> Flowchart showing the calculation of MF Rate and Endemicity Rate based on survey data would be useful here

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
