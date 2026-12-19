---
status: pending
tags: []
subject: Radiology
topic: General Radiology
up: 16
---

# ALARA Approach

# The ALARA Principle in General Radiology

## Core Concept and Definition
**ALARA** stands for **A**s **L**ow **A**s **R**easonably **A**chievable. It is the foundational principle of radiation safety, dictating that any exposure to ionizing radiation must be kept to the absolute minimum necessary to achieve the desired diagnostic or therapeutic outcome. 

The primary goal of the ALARA approach is twofold:
*   **Eliminate Deterministic Effects:** These are predictable, dose-dependent side effects with a clear threshold, such as skin erythema, hair loss (epilation), and cataract formation. 
*   **Minimize Stochastic Effects:** These are random, "all-or-none" events that do not have a dose threshold, meaning any amount of radiation carries a risk. The probability of these effects (such as cancer induction and genetic mutations) increases with the dose, but the severity does not.

## The Three Pillars of Radiation Protection
The ALARA principle is practically applied through three fundamental components: **Time, Distance, and Shielding**. 

*Mnemonic to remember the pillars:* **TDS** stands for **T**iny **D**oses **S**ave! (Time, Distance, Shielding).

### 1. Time
The total radiation dose received by a patient or healthcare worker is directly proportional to the total time spent in the radiation field. 
*   **For Staff:** Minimize the time spent near the radiation source. Do not energize the X-ray tube when personnel are unnecessarily close.
*   **For Patients:** Use equipment that allows for shorter exposure times. High-frequency generators and fast digital imaging systems provide shorter exposure times, significantly reducing motion blur and total radiation time. In fluoroscopy, techniques like "last-frame-hold" and pulsed fluoroscopy heavily reduce "beam-on" time.

### 2. Distance
Radiation intensity follows the **Inverse Square Law**, meaning the exposure rate from a point source is inversely proportional to the square of the distance from the source. 
*   **Formula:** I = 1/d² (Where I is intensity and d is distance).
*   **Application:** Doubling your distance from the X-ray source decreases your radiation exposure by a factor of 4. Operators and personnel should stand at least 2 meters away from the X-ray tube and patient during portable examinations. 
*   **Source-to-Object Distance (SOD):** Increasing the distance between the X-ray source and the patient reduces beam divergence and decreases the integral dose to the patient's skin.

### 3. Shielding
When maximizing distance and minimizing time are not enough, protective shielding must be utilized to attenuate the radiation beam. 
*   **Staff Protection:** Occupational workers must wear lead aprons. A standard 0.5 mm thick lead apron reduces radiation exposure by a factor of 10. Other protective gear includes thyroid shields, lead-lined goggles, and lead gloves.
*   **Structural Shielding:** Imaging rooms are built with protective barriers. Primary barriers (walls hit directly by the X-ray beam) and secondary barriers (protecting against scatter and leakage) are constructed using specific half-value thicknesses of brick, concrete, or lead.
*   **Patient Protection:** Gonad and eye shields should be used on patients when they do not interfere with the diagnostic area of interest.

## Implementation of ALARA in Clinical Practice

### Optimization of Technical Factors
*   **High kVp and Low mAs:** The milliampere-seconds (mAs) directly control the quantity of X-ray photons, while peak kilovoltage (kVp) controls the penetration power. Using a higher kVp allows for a lower mAs, which drastically reduces the radiation dose to the patient (though it mildly reduces image contrast, it creates a wider latitude of acceptable exposures).
*   **Filtration:** Metallic filters (typically 2.5 mm Aluminum equivalent for general radiography) are placed in the X-ray beam path to absorb low-energy, non-penetrating X-rays. These low-energy rays do not contribute to the image but significantly increase the patient's skin dose.
*   **Collimation (Beam Restriction):** The rule of thumb is to use the smallest possible field size. Tight collimation restricts the X-ray beam to the exact area of clinical interest, reducing the volume of irradiated tissue and minimizing scatter radiation (which also improves image contrast).
*   **Intensifying Screens:** In conventional radiography, screens convert X-ray energy into visible light, amplifying the effect of the X-rays on the film. This allows for a massive reduction in the mAs required, greatly lowering the patient's dose.

### Protecting Vulnerable Populations
*   **The 10-Day Rule:** For females of reproductive age, non-urgent radiological examinations of the abdomen and pelvis should be scheduled within the first 10 days of the menstrual cycle. This ensures that the procedure is performed prior to ovulation, preventing accidental radiation exposure to an undiagnosed early pregnancy.
*   **Pediatric Considerations:** Children are significantly more vulnerable to the stochastic effects of radiation due to their longer life expectancy and rapidly dividing cells. Their doses must be optimized carefully. A CT head scan for an infant delivers an effective dose about 4 times higher than that of an adult if technical parameters are not appropriately downscaled. 

## Radiation Dose Limits and Guidelines

Various national and international bodies govern radiation exposure limits to enforce the ALARA principle.

| Governing Body | Occupational Worker Limits | General Public Limits | Pregnant Females / Fetus |
| :--- | :--- | :--- | :--- |
| **ICRP (International Commission on Radiological Protection)** | <ul><li>20 mSv/year (averaged over 5 years)</li><li>Maximum of 50 mSv in any single year</li><li>Total < 100 mSv in 5 years</li></ul>, | 1 mSv/year, | < 1 mSv equivalent dose to the fetus, |
| **AERB (Atomic Energy Regulatory Board - India)** | <ul><li>30 mSv in any single year</li><li>Must remain < 100 mSv over 5 years</li></ul>, | 1 mSv/year | < 1 mSv |
| **NCRP (National Council on Radiation Protection)** | <ul><li>50 mSv in a year</li><li>Lifetime cumulative dose = Age in years × 10 mSv</li></ul> | 1 mSv/year | Not explicitly isolated, follows general principles |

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
