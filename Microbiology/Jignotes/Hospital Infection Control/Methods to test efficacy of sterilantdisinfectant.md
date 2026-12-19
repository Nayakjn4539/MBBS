---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 452
---
# Methods to test efficacy of sterilantdisinfectant

### **Testing of Disinfectants**

To evaluate the efficacy and reliability of disinfectants used in hospital infection control, various standardization tests are employed. These tests assess the microbicidal activity under different simulated conditions.

*   **Phenol Coefficient Test (or Rideal-Walker Test)**
    *   **Purpose:** Tests the basic efficacy of a disinfectant.
    *   **Principle:** It determines the dilution of the test disinfectant that sterilizes a suspension of *Salmonella Typhi* in a given time, divided by the dilution of phenol that sterilizes the suspension in the same time. 
*   **Chick-Martin Test**
    *   **Purpose:** Tests the efficacy of a disinfectant in the presence of organic matter.
    *   **Principle:** It is a modification of the Rideal-Walker Test where the disinfectants act in the presence of organic loads (e.g., dried yeast or feces) to simulate natural, dirty environmental conditions.
*   **Capacity Test (or Kelsey-Sykes Test)**
    *   **Purpose:** Tests the capacity of a disinfectant to retain its activity when repeatedly used.
    *   **Principle:** It evaluates the disinfectant's ability to remain effective even when the microbiological load keeps increasing (simulating repeated use in a hospital setting).
*   **In-use Test (or Kelsey and Maurer Test)**
    *   **Purpose:** Determines whether the chosen disinfectant is effective for actual use in hospital practice and checks for contamination.
    *   **Principle:** The liquid phase of the disinfectant solution currently in use in the hospital is examined quantitatively for viable organisms (e.g., standard strain of pathogenic *Staphylococcus*). It confirms if the working dilution is safe and free from contamination.

| Test Name | Alternate Name | Property Tested |
| :--- | :--- | :--- |
| **Phenol Coefficient Test** | Rideal-Walker Test | Efficacy compared to phenol |
| **Chick-Martin Test** | - | Efficacy in presence of organic matter |
| **Capacity Test** | Kelsey-Sykes Test | Capacity to retain activity under increasing microbial load |
| **In-use Test** | Kelsey and Maurer Test | Detection of contamination in hospital practice |

---

### **Sterilization Control (Testing Efficacy of Sterilants)**

The efficacy of sterilization methods must be strictly monitored using physical, chemical, and biological indicators to ensure that all forms of microbial life, including highly resistant [[Spores#Bacterial Spores|bacterial spores]], are completely destroyed.

#### **1. Physical Indicators**
*   **Temperature chart recorders** and pressure gauges are used to monitor the exact temperature, pressure, and duration of the cycle for methods like the autoclave and [[Dry heat Sterilizer#Hot Air Oven|hot air oven]].

#### **2. Chemical Indicators**
Chemical indicators undergo a visible color change when exposed to specific temperatures or sterilization conditions.
*   **Autoclave tapes** (e.g., Bowie-Dick tapes): Used for the autoclave.
*   **Browne's tube No. 1**: Used as a chemical indicator for the autoclave.
*   **Browne's tube No. 3**: Used as a chemical indicator for the hot air oven.

#### **3. Biological Indicators**
Biological indicators are considered the most reliable method for testing sterilization efficacy. They utilize preparations of specific, highly resistant bacterial spores. If the sterilization process is effective, these spores are destroyed and will fail to grow when subsequently inoculated into an appropriate culture medium.

> [!warning] Diagram Alert
> Table mapping various sterilization methods to their specific biological indicators

| Sterilization Method | Biological Indicator (Spores of) |
| :--- | :--- |
| **Autoclave (Moist Heat)** | *Geobacillus stearothermophilus* (formerly *Bacillus stearothermophilus*) |
| **Hot Air Oven (Dry Heat)** | *Bacillus atrophaeus* (formerly *Bacillus subtilis subsp. niger*) OR non-toxigenic *[[Clostridium tetani]]* |
| **Filtration** | *Brevundimonas diminuta* OR *Serratia marcescens* (tests filter pore integrity) |
| **[[Radiation Carcinogenesis#Ionizing Radiation\|Ionizing Radiation]] (Gamma rays)** | *Bacillus pumilus* |
| **Ethylene Oxide (ETO) Gas** | *Bacillus globigii* / *Bacillus atrophaeus* |
| **[[Plasma Sterilization]] (H2O2)** | *Geobacillus stearothermophilus* OR *Bacillus atrophaeus* |
| **Low Temperature Steam Formaldehyde (LTSF)** | *Geobacillus stearothermophilus* |

> **Mnemonic for Disinfectant Tests:**
> **R**eal **C**hicks **K**eep **M**oving 
> **R**ideal-Walker (Efficacy) -> **C**hick-Martin (Organic matter) -> **K**elsey-Sykes (Capacity) -> **M**aurer's In-use (Contamination)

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
