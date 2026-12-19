---
status: exam
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 158
---

# Plan a Filarial survey for a village of 500 population

### **Filarial Survey Plan (Village of 500 Population)**

**Sampling Strategy and Target Population**
According to the **National Institute of Communicable Diseases (NICD)** standards, the sample size for a filarial survey depends on the purpose of the study:
*   **Routine Survey:** 5–7% of the population. For a village of 500, the sample size will be **25 to 35 individuals**.
*   **Evaluation Survey:** At least 20% of the population. For a village of 500, the sample size will be **100 individuals**.
*   *Note:* The sample selected must be perfectly random, representative, and cover all age groups and both sexes. 

> [!warning] Diagram Alert
> Flowchart depicting the step-by-step methodology of a Filarial Survey from Sample Selection to Entomological Assessment and Data Analysis

---

### **Components of a Filarial Survey**

> **💡 Mnemonic:** **M**y **C**at **S**wallowed **X**-ray **E**quipment!
> *   **M** – **M**ass Blood Survey
> *   **C** – **C**linical Survey
> *   **S** – **S**erological Tests
> *   **X** – **X**enodiagnosis
> *   **E** – **E**ntomological Survey

**1. Mass Blood Survey (Gold Standard)**
Definitive diagnosis depends on demonstrating living parasites in the human body. 
*   **Night Blood Smear:** Because *Wuchereria bancrofti* and *Brugia malayi* exhibit nocturnal periodicity, 20 cu. mm (4 drops) of capillary blood is collected by a deep finger prick between **8:30 PM and 12:00 Midnight**. Thick smears are prepared, dehemoglobinized, stained (with Leishman or methylene blue), and examined under a microscope.
*   **Membrane Filter Concentration (MFC):** This is the most sensitive method currently available for detecting low-density microfilaraemia using larger volumes of venous blood.
*   **DEC Provocation Test:** 100 mg of Diethylcarbamazine (DEC) is administered orally to induce microfilariae (Mf) to appear in the peripheral blood during the daytime. Mf peaks within an hour, and the blood is examined 1 hour post-administration.

**2. Clinical Survey**
Conducted simultaneously during the blood collection. The population is examined for:
*   *Acute Manifestations:* Filarial fever, adeno-lymphangitis, and epididymo-orchitis.
*   *Chronic Manifestations:* Lymphoedema, elephantiasis (limbs, breasts, genitalia), hydrocele, and chyluria.

**3. Serological Tests**
Used to detect antibodies against microfilariae and adult worms. 
*   Tests include immunofluorescent techniques, complement-fixing techniques, and ELISA (Fila test). 

**4. Xenodiagnosis**
Employed when low-density microfilaraemia is strongly suspected but blood smears are repeatedly negative. 
*   Infection-free mosquitoes are allowed to feed on the patient and are dissected 2 weeks later to demonstrate the presence of developing parasites.

**5. Entomological Survey**
A complete filarial survey requires an investigation of the insect vector (e.g., *Culex quinquefasciatus* or *Mansonia*).
*   General mosquito collection from houses.
*   Dissection of female vector species to detect stage III (infective) developmental forms of the parasite.
*   Study of the extent and type of breeding places (e.g., open ditches, septic tanks, polluted water).

---

### **Assessment Parameters (Indices)**

Once the data is collected from the village, the results are expressed using specific epidemiological parameters to define the burden of the disease. 

**Table: Parasitological Indices**

| Index | Definition / Formula | Significance |
| :--- | :--- | :--- |
| **Microfilaria (Mf) Rate** | Percentage of persons showing Mf in 20 cu. mm of peripheral blood. | Indicates the *prevalence of infection* in the community. |
| **Filarial Endemicity Rate** | Percentage of persons showing Mf in blood **OR** disease manifestations **OR** both. | Indicates the *prevalence of the disease* in the area. |
| **Microfilarial Density** | Number of Mf per unit volume (20 cu. mm) of blood in individual samples. | Indicates the *intensity/severity of infection* in a specific individual. |
| **Average Infestation Rate** | Average number of Mf per positive slide. | Indicates the overall *prevalence of microfilaraemia* as a public health hazard. |

**Entomological Indices**
*   **Vector density:** Number of mosquitoes per 10 man-hour catch.
*   **Infectivity rate:** Percentage of mosquitoes positive for infective (Stage III) larvae.
*   **Annual biting rate:** Used for the assessment of active transmission.

---

### **🩺 Clinical Relevance & Public Health Action**
Calculating these indices in a surveyed village dictates the **Mass Drug Administration (MDA)** strategy. If the Microfilaria rate is ≥ 1%, the village requires annual MDA (Diethylcarbamazine + Albendazole ± Ivermectin) for the entire eligible population to interrupt transmission. The clinical survey simultaneously helps line-list patients requiring morbidity management (e.g., foot hygiene training to prevent acute dermato-lymphangio adenitis, and surgical referrals for hydrocele).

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
