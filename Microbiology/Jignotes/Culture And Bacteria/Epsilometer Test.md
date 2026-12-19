---
status: pending
tags: []
subject: Microbiology
topic: Culture And Bacteria
up: 65
---

# Epsilometer Test

### Epsilometer Test (E-test)

**Overview**
The Epsilometer test, commonly known as the E-test, is a highly specific phenotypic method used in clinical [[Infective endocarditis#Microbiology|microbiology]] for antimicrobial susceptibility testing. It is a quantitative technique specifically designed to determine the precise minimum inhibitory concentration (MIC) of an antibiotic against a targeted bacterium.

**Principle**
The E-test ingeniously integrates the underlying mechanisms of two classic testing techniques:
*   **Dilution**: It utilizes a predefined, continuous concentration gradient of an antimicrobial agent.
*   **[[Diffusion]]**: The antibiotic continuously diffuses from the test strip into the surrounding culture medium.

**Components and Procedure**
*   **The Strip**: The procedure uses a specialized absorbent strip (frequently referred to as an e-strip). This strip features a predefined antibiotic concentration gradient immobilized along its length, paired with a printed numerical scale for easy reading.
*   **Inoculation**: A uniform lawn inoculum of the test organism is swabbed over the surface of an appropriate solid culture medium (such as Mueller-Hinton agar).
*   **Application**: The E-test strip is placed directly onto the surface of the freshly inoculated plate. 
*   **Incubation**: The plate is subsequently incubated at the appropriate temperature to allow bacterial growth and the simultaneous diffusion of the antibiotic into the agar.

> [!warning] Diagram Alert
> Schematic drawing of an E-test on an agar plate showing the absorbent strip with a numerical scale and the characteristic elliptical zone of inhibition surrounding it

**Interpretation of Results**
*   **Formation of the Zone**: As the bacteria grow, the diffusing antibiotic prevents growth at susceptible concentrations, forming a distinct elliptical zone of inhibition surrounding the strip.
*   **Reading the MIC**: The MIC value is determined by locating the exact point on the printed scale where the edge of the ellipse intersects the antibiotic strip. 
*   **Presence vs. Absence**: If the zone of inhibition is fully present and intersects the strip, a precise MIC is obtained. If there is no visible zone of inhibition, the bacterium is deemed highly resistant.

### Comparison of Antimicrobial Susceptibility Testing Methods

| Testing Method | Measurement Principle | Result Output | Key Feature |
| :--- | :--- | :--- | :--- |
| **Kirby-Bauer disk diffusion method** | Diffusion | Zone of inhibition diameter | Qualitative measurement (Sensitive, Intermediate, Resistant) |
| **Broth dilution method** | Dilution | MIC | Identifies the lowest concentration resulting in a clear broth (no visible growth) |
| **Epsilometer test (E-test)** | Diffusion and Dilution | MIC | Uses an absorbent strip to create an elliptical zone of inhibition for exact quantification |

**Mnemonic**
To easily recall the visual and functional characteristics of the E-test, remember the **3 E's**:
*   **E**psilometer strip
*   **E**lliptical zone of inhibition
*   **E**xact MIC value

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
