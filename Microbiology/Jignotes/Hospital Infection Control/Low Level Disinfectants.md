---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 450
---

# Low Level Disinfectants

### Definition and Spectrum of Activity
Low-level disinfectants are chemical agents used in hospital infection control to manage and reduce the microbial load on surfaces and certain medical items. 
*   **Microbial Spectrum:** They effectively destroy most vegetative bacteria, some fungi, and enveloped viruses.
*   **Limitations:** They are typically ineffective against more resistant organisms, meaning they do *not* predictably destroy tubercle bacilli (e.g., [[Mycobacterium tuberculosis]]), [[Spores#Bacterial Spores|bacterial spores]], or nonenveloped viruses.

### Indications: Spaulding's Classification
Under Spaulding's classification of medical devices, patient-care items and environmental surfaces are categorized based on their degree of infection risk. Low-level disinfectants are specifically indicated for:
*   **Non-critical devices:** Items that come into contact only with intact skin and do not penetrate sterile tissues or touch mucous membranes.
*   **Non-critical environmental surfaces:** Surfaces in the healthcare setting that have less direct contact with the patient.

**Examples of Non-Critical Items:**
*   Blood pressure cuffs and ECG electrodes
*   Bedpans and crutches
*   Stethoscopes and clinical thermometers
*   Surfaces of medical equipments, examination tables, and computers

> **Mnemonic for Non-Critical Items: BEST BC**
> *   **B** - Blood pressure cuffs / Bedpans
> *   **E** - ECG electrodes / Examination tables
> *   **S** - Stethoscopes
> *   **T** - Thermometers
> *   **B** - Bedpans
> *   **C** - Crutches / Computers

> [!warning] Diagram Alert
> Flowchart illustrating Spaulding's Classification of medical devices categorized by critical, semi-critical, and non-critical items with their required level of disinfection

### Common Low-Level Disinfectants
The following chemical agents are widely used for low-level disinfection in hospital settings:

| Class of Disinfectant | Examples / Composition | Key Uses & Characteristics |
| :--- | :--- | :--- |
| **Quaternary ammonium compounds** | Cetrimonium bromide, Benzalkonium chloride | Used at a concentration of 0.4–1.6% for general low-level surface disinfection. |
| **Alcohols** | Isopropyl alcohol (60–95%), Ethyl alcohol | Act as low-to-intermediate level disinfectants. Routinely used to soak clinical thermometers for 10-15 minutes and formulated into hand rubs. |
| **Combined Antiseptic/Disinfectants** | Savlon | Contains [[cetrimide]] (3%) and chlorhexidine (0.3%). |
| **Phenolic derivatives** | Dettol | Contains chloroxylenol. |

### Efficacy and Quality Testing of Disinfectants
To ensure that disinfectants function appropriately under clinical conditions, hospitals and microbiology laboratories employ several standardized tests:
*   **Rideal-Walker test (Phenol coefficient test):** Determines the basic efficacy of the disinfectant by comparing it to phenol using a suspension of *Salmonella Typhi*.
*   **Chick-Martin test:** Assesses the efficacy of the disinfectant in the presence of organic matter (like dried yeast or feces), which simulates natural clinical conditions.
*   **Kelsey-Sykes test:** Evaluates the true *capacity* of the disinfectant to handle repeated microbial additions.
*   **Maurer's in-use test:** Checks for the *contamination* of the disinfectant solution currently being used in clean and dirty conditions in the hospital.

> **Mnemonic for Disinfectant Testing: RICK**
> *   **R** - **Rideal-Walker test** (Efficacy/Phenol coefficient)
> *   **I** - **In-use test** of Maurer (Contamination check)
> *   **C** - **Chick-Martin test** (Efficacy with organic matter)
> *   **K** - **Kelsey-Sykes test** (Capacity)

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
