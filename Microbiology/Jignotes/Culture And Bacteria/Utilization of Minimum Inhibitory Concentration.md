---
status: pending
tags: []
subject: Microbiology
topic: Culture And Bacteria
up: 66
---

# Utilization of Minimum Inhibitory Concentration

### Utilization of Minimum Inhibitory Concentration (MIC)

**Definition**
The Minimum Inhibitory Concentration (MIC) is defined as the lowest concentration of an antimicrobial agent that will inhibit the visible growth of a microorganism after an overnight incubation period. It is a critical quantitative measure used in Antimicrobial Susceptibility Testing to determine the exact susceptibility of a bacterial isolate to a specific drug. 

---

#### Clinical Utilization and Significance

The utilization of MIC is foundational in clinical microbiology and infectious disease management. 

*   **Guiding Antimicrobial Therapy:** To provide effective antimicrobial therapy, the clinically obtainable antibiotic concentration in the patient's body fluids (e.g., serum, [[cerebrospinal fluid]]) must comfortably exceed the MIC of the infecting pathogen. 
*   **Managing Treatment Failures:** Quantitative susceptibility testing determining the exact MIC is necessary for patients who either fail to respond to standard empiric therapy or who relapse during ongoing treatment.
*   **Treating Deep-Seated Infections:** Essential for accurately dosing antibiotics in severe, life-threatening, or difficult-to-penetrate infections, such as bacterial endocarditis or pyogenic meningitis.
*   **Determining the Minimum Bactericidal Concentration (MBC):** The MIC serves as the baseline to further calculate the Minimum Bactericidal Concentration (MBC). Tubes showing no visible growth in MIC testing are subcultured onto antibiotic-free media to determine the lowest concentration required to kill 100% of the bacteria. 
*   **Tracking Antimicrobial Resistance:** Helps epidemiologists and clinicians track the creeping elevations in antibiotic resistance among hospital flora (e.g., assessing Vancomycin Intermediate Staphylococcus aureus or VISA).

---

#### Methods of MIC Determination 

> [!warning] Diagram Alert
> Flowchart demonstrating the Broth Dilution Method showing serially diluted test tubes, indicating the MIC at the first clear tube, and subsequent plating to find the MBC

**1. Broth Dilution Method**
*   *Procedure:* Serial dilutions of the antimicrobial agent are prepared in Mueller-Hinton broth across a series of test tubes. 
*   *Inoculation:* A fixed, standardized amount of the test organism suspension is added to each tube.
*   *Incubation:* Tubes are incubated at 37°C for 18 hours.
*   *Interpretation:* The MIC is noted at the lowest concentration of the drug where the broth remains completely clear (no visible bacterial growth).

**2. Agar Dilution Method**
*   *Procedure:* Serial dilutions of the drug are prepared directly in molten agar and poured into Petri dishes.
*   *Advantage:* The test strain is spot-inoculated, making it highly convenient to test several different bacterial strains simultaneously against the same antibiotic concentration.

**3. E-test (Epsilometer test)**
*   *Procedure:* Utilizes a combination of diffusion and dilution concepts. A plastic E-strip containing a pre-defined, continuous gradient of an antibiotic is placed on an inoculated agar plate.
*   *Interpretation:* After incubation, an elliptical zone of inhibition forms. The MIC is read directly from the scale printed on the strip at the exact point where the ellipse intersects the strip.

**4. Automated Methods**
*   Systems like the Vitek System and Phoenix method utilize microbroth dilution within specialized reagent cards or microtiter plates. 
*   Photometers continuously measure color or turbidity changes to provide rapid MIC values alongside bacterial identification.

*Mnemonic to remember MIC testing methods:* **BEAM**
*   **B**roth dilution
*   **E**-test
*   **A**gar dilution
*   **M**icrobroth/Automated methods

---

#### Comparison: MIC vs. MBC

Understanding the difference between MIC and MBC helps dictate whether a bacteriostatic drug or a bactericidal drug is utilized.

| Feature | Minimum Inhibitory Concentration (MIC) | Minimum Bactericidal Concentration (MBC) |
| :--- | :--- | :--- |
| **Definition** | Lowest concentration that *inhibits visible growth*. | Lowest concentration that *kills 100% of the bacteria*. |
| **Visual Indicator** | First clear tube in a serial dilution broth. | First agar plate showing absolutely no growth after subculturing clear tubes. |
| **Clinical Value** | Determines if the organism is susceptible, intermediate, or resistant. | Essential for treating immunocompromised patients or serious infections like [[Infective Endocarditis\|endocarditis]] where host defenses are inadequate. |
| **Drug Action Type** | Correlates with both bacteriostatic and bactericidal actions. | Defines true bactericidal activity. |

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
