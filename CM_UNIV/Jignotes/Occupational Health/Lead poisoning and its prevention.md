---
status: pending
tags: []
subject: Community medicine
topic: Occupational Health
up: 520
---

# Lead poisoning and its prevention

### **Lead Poisoning in Occupational Health**

Lead poisoning, clinically known as _**Plumbism**_, _**Saturnism**_, or _**Painter’s Colic**_, is one of the most common and significant occupational toxicities worldwide. 

#### **Agent and Sources of Exposure**
*   **Occupational Sources:** Lead is utilized in over 200 industries due to its low boiling point, anti-corrosive properties, and ability to easily mix into alloys. High-risk occupations include manufacturing of storage batteries, ship building, printing, pottery, rubber industry, and glass manufacturing.
*   **Non-Occupational (Environmental) Sources:** The greatest source of environmental lead is gasoline/automobile exhaust. Other sources include lead pipes for drinking water, lead-based paints on toys or window sills, and lead-glazed containers. 

#### **Modes of Absorption**
Lead enters the human body via three primary routes:
1.  <u>**Inhalation:**</u> The **most common mode** of absorption in industrial settings is inhaling lead fumes and dust.
2.  <u>**Ingestion:**</u> Through contaminated food, drinks, or unwashed hands. Minute particles trapped in the upper respiratory tract can also be swallowed.
3.  <u>**Skin (Cutaneous):**</u> Inorganic lead is *not* absorbed through the skin. Only **organic lead compounds** (e.g., tetraethyl lead) are lipid-soluble and absorbed cutaneously.

#### **Pathogenesis & Toxicokinetics**
*   **Distribution:** About 90% of ingested lead is excreted in feces. Absorbed lead enters the bloodstream (95% enters erythrocytes) and is transported to the liver, kidneys, and finally the **bones**, where it settles. 
*   **Mechanism of Toxicity:** Lead exerts its toxic action by combining with the essential **sulfhydryl (SH) groups** of enzymes, notably interfering with porphyrin synthesis and carbohydrate metabolism. It also alters membrane permeability, causing potassium leakage from erythrocytes.

> [!warning] Diagram Alert
> Flowchart showing routes of lead absorption (inhalation/ingestion/skin) -> entry into blood/erythrocytes -> distribution to soft tissues (liver/kidney) -> ultimate deposition in bones

---

#### **Clinical Picture**
The clinical presentation depends largely on whether the exposure is to inorganic or organic lead:

**1. Inorganic Lead Poisoning:**
*   **Facial Pallor:** The earliest and most consistent sign.
*   **Anemia:** Microcytic hypochromic anemia with characteristic **basophilic stippling** (punctate basophilia) of red blood cells. 
*   **Lead Colic:** Severe abdominal cramps with obstinate constipation (sometimes diarrhea).
*   **Burtonian Line:** A characteristic blue-black lead sulphide line on the gums, typically in the upper jaw.
*   **Lead Palsy:** Peripheral neuropathy classically presenting as **wrist drop** or **foot drop**.

**2. Organic Lead Poisoning:**
*   Organic compounds primarily affect the Central Nervous System (CNS). 
*   Manifestations include insomnia, headache, mental confusion, delirium, and severe **lead encephalopathy**.

> **💡 Mnemonic to remember the Clinical Features of Plumbism:**
> **A B C D E F**
> *   **A**nemia (Microcytic hypochromic) & **A**bdominal colic
> *   **B**asophilic stippling & **B**urtonian line (blue line on gums)
> *   **C**onstipation
> *   **D**rop (Wrist drop / Foot drop)
> *   **E**ncephalopathy
> *   **F**acial pallor (Earliest sign!)

---

#### **Diagnosis & Laboratory Investigations**
A diagnosis is established via an occupational history of exposure, clinical signs, and specific biochemical markers. 

| Laboratory Parameter | Value Indicating Toxicity / Exposure | Clinical Significance |
| :--- | :--- | :--- |
| **Coproporphyrin in Urine (CPU)** | > 150 mcg/L | A highly useful and practical **screening test**. |
| **Amino Levulinic Acid in Urine (ALAU)** | > 5 mg/L | Clearly indicates lead absorption. |
| **Blood Lead Level** | > 70 mcg/100 ml | The threshold at which clinical symptoms typically appear. |
| **Urine Lead Level** | > 0.8 mg/L | Indicates lead exposure and absorption. |
| **Peripheral Blood Smear** | Presence of Punctate Basophilia | **Basophilic stippling** of RBCs is a sensitive hematological parameter. |

---

#### **Prevention & Control in Industry**
Preventing lead toxicity requires a multi-pronged occupational health approach:

1.  **Substitution:** Replacing lead compounds with less toxic materials wherever possible.
2.  **Isolation & Enclosure:** Harmful processes that generate lead dust or fumes must be strictly segregated and enclosed.
3.  **Local Exhaust Ventilation:** Installing adequate exhaust systems to promptly remove toxic fumes and dust from the breathing zone.
4.  **Working Atmosphere Limits:** Lead concentration in the factory air must be strictly maintained **below 2.0 mg per 10 cubic meters**.
5.  **Good Housekeeping:** Using wet sweeping to clean floors, benches, and machines to prevent dust from becoming airborne.
6.  **Personal Protection:** Issuing approved respirators, masks, and protective clothing to workers.
7.  **Personal Hygiene:** Strict hand washing before meals. Eating must be completely prohibited inside the work areas. Plentiful washing facilities should be provided.
8.  **Periodic Medical Examination:** Regular monitoring of workers, including blood lead levels, ALAU, Hb%, and screening for basophilic stippling, is essential for early detection.

---

#### **Treatment & Management**
*   **Immediate Removal:** Stop further exposure immediately and remove the worker from the hazardous environment.
*   **Gastrointestinal Clearance:** Administer a saline purge to safely clear any unabsorbed lead remaining in the gut.
*   **Chelation Therapy (Clinical Relevance):** The definitive pharmacological treatment relies on chelating agents which bind to lead and promote its urinary excretion. 
    *   **D-Penicillamine** (Oral)
    *   **Calcium EDTA (Ca-EDTA)** (Intravenous)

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
