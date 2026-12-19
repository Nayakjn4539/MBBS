---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 458
---

# Water Surveillance

Water surveillance involves the regular testing of drinking water supplies for biological, chemical, and physical quality to ensure it is fit for human consumption and free from potentially dangerous pathogens. Water that meets these criteria is referred to as **Wholesome water**.

### Characteristics of Wholesome Water
*   **Biological quality**: Free from pathogenic microorganisms.
*   **Chemical quality**: Free from harmful chemicals, metals, solvents, [[pesticides]], and hydrocarbons.
*   **Physical quality**: Pleasant taste, color, and odor.

---

### Microbial Flora of Water
The bacterial flora found in water sources can be categorized based on their origin and public health significance:
1.  **Natural water bacteria and Soil bacteria**: Arise from decomposing organic matter and are generally non-pathogenic (e.g., saprophytes).
2.  **Sewage bacteria (Intestinal bacteria)**: Indicate fecal pollution and the potential presence of pathogens causing waterborne diseases (e.g., *[[Vibrio cholerae]]*, *[[Enteric Fever|Salmonella]]*, *[[Shigella]]*).

---

### Indicator Organisms
Instead of routinely searching for specific fastidious pathogens, water surveillance relies on detecting **indicator organisms**. Their presence signifies fecal contamination and the potential risk of co-existing enteric pathogens.

*   ***[[Escherichia coli]]***: The most reliable and specific indicator of recent human fecal pollution.
*   ***Streptococcus faecalis* (Fecal streptococci)**: Indicates recent fecal contamination.
*   ***[[Clostridium perfringens]]***: Its spores are highly resistant to environmental changes and chlorination. Its presence (with the absence of *E. coli*) indicates **remote or distant fecal pollution**.

**Mnemonic for Indicator Organisms:**
To remember the top indicators of fecal contamination, think **"E.F.C."** (Every Fecal Contamination):
*   **E** - *Escherichia coli*
*   **F** - *Fecal streptococci*
*   **C** - *Clostridium perfringens*

---

### Methods of Bacteriological Analysis of Water

#### 1. Standard Plate Count (Viable Count)
This test estimates the total bacterial load in the water sample. The water is cultured on solid media, and colonies are counted after incubation.
*   **Incubation at 22°C**: Detects naturally occurring saprophytes (environmental flora).
*   **Incubation at 37°C**: Detects parasitic bacteria derived from human or animal fecal pollution. 

#### 2. Detection of Coliforms
The detection and counting of coliforms are generally performed using the **Multiple Tube Method**, which is divided into three sequential stages: ^e10eec

**A. Presumptive Coliform Test**
*   **Principle**: Measured volumes of the water sample are inoculated into tubes containing **MacConkey purple broth** (a double-strength and single-strength medium).
*   **Procedure**: 
    *   50 mL water added to 50 mL double-strength broth (1 tube).
    *   10 mL water added to 10 mL double-strength broth (5 tubes).
    *   1 mL water added to 5 mL single-strength broth (5 tubes).
*   **Observation**: Incubated at 37°C for 48 hours. A positive test shows a color change from purple to yellow (indicating lactose fermentation) and gas accumulation in the inverted **Durham's tube**.
*   **Result Interpretation**: The number of positive tubes is compared against a standard statistical table to determine the **Most Probable Number** (MPN) of coliforms per 100 mL of water.

> [!warning] Diagram Alert
> flowchart showing the multiple tube method and mpn technique involving presumptive, confirmed, and completed tests

**B. Confirmed Test / Eijkman Test**
*   **Purpose**: Differentiates true fecal coliforms (*E. coli*) from non-fecal environmental coliforms.
*   **Procedure**: Subcultures from the positive presumptive tubes are incubated at **44°C** (or 45.5°C) in fresh broth. 
*   **Observation**: Only thermotolerant E. coli will continue to ferment lactose and produce gas at this elevated temperature, confirming active fecal contamination.

**C. Completed Test**
*   Positive tubes from the confirmed test are plated on solid differential media (like MacConkey agar) to demonstrate the presence of Gram-negative, non-sporing bacilli.

#### 3. Detection of Other Indicators
*   **Fecal streptococci**: Subcultured from positive presumptive tubes into **glucose azide broth** and incubated at 45°C. Acid production confirms the presence of streptococci.
*   ***Clostridium perfringens***: Detected by inoculating the water into **litmus milk** medium, heating to 80°C to kill vegetative cells (leaving spores intact), and incubating anaerobically to look for the characteristic **stormy clot reaction**.

---

### Interpretation of Water Quality
Based on the Most Probable Number (MPN) of coliforms per 100 mL, drinking water is graded to assess its safety for human consumption.

| Quality of Drinking Water | MPN / 100 mL of water (Coliform Count) |
| :--- | :--- |
| **Excellent** | 0 |
| **Satisfactory** | 1 - 3 |
| **Intermediate** | 4 - 9 |
| **Unsatisfactory** | > 10 |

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
