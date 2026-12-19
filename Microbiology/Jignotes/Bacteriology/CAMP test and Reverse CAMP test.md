---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 133
---
# CAMP test and Reverse CAMP test

### CAMP Test

**Definition and Background**
The CAMP test is an essential biochemical test named after its discoverers: Christie, Atkins, and Munch-Petersen. It is primarily utilized in diagnostic microbiology for the presumptive identification of specific gram-positive bacteria based on their synergistic hemolytic activity.

**Principle**
The test relies on the production of CAMP factor, a diffusible extracellular phospholipase enzyme secreted by certain bacteria. When CAMP factor comes into contact with beta-lysin (or beta hemolysin) produced by [[Staphylococcus aureus]], the two enzymes act synergistically on the red blood cells in the culture medium, leading to an enhanced, localized zone of complete red blood cell lysis.

**Procedure**
1. Obtain a standard sheep blood agar plate.
2. Inoculate a single, straight line of beta-hemolytic Staphylococcus aureus down the center of the plate.
3. Streak the suspected test organism perpendicularly to the Staphylococcus aureus streak. 
4. *Crucial step:* Leave a narrow gap of 1 to 2 mm between the two streak lines; do not let them touch.
5. Incubate the plate aerobically at 37°C for 18–24 hours.

*Note on alternate methodologies:* The test can also be performed using a rapid spot CAMP test by directly applying a drop of extracted beta-lysin onto the colonies, or via a CAMP disc method where a disc impregnated with beta-lysin is placed on the agar. 

**Interpretation**
*   **Positive Result:** A classic arrowhead-shaped or butterfly-like zone of enhanced beta-hemolysis forms at the junction where the two streaks meet, pointing toward the streak of the test organism.
*   **Negative Result:** No distinct enhancement of hemolysis is observed at the intersection.

**Clinically Important Positive Organisms**
*   [[Streptococcus agalactiae]] (Group B Streptococcus / GBS)
*   [[Listeria monocytogenes]]

> [!warning] Diagram Alert
> Illustration showing a blood agar plate with a vertical central streak of Staphylococcus aureus and a horizontal perpendicular streak of Streptococcus agalactiae. At the intersection, an exaggerated arrowhead-shaped clear zone of beta-hemolysis is seen pointing toward the S. agalactiae line.

---

### Reverse CAMP Test

**Definition and Background**
The Reverse CAMP test is a variation of the classic CAMP test utilized primarily to identify specific obligate anaerobes. 

**Principle**
In this test, the roles are essentially reversed. It demonstrates the synergistic hemolysis between the alpha toxin (which possesses lecithinase activity) produced by the test organism and the CAMP factor produced by a known strain of Streptococcus agalactiae. 

**Procedure**
1. Inoculate a straight line of a known Streptococcus agalactiae (GBS) strain on a blood agar plate.
2. Streak the suspected test organism perpendicularly to the GBS line, again leaving a narrow gap of 1–2 mm.
3. Incubate the plate under anaerobic conditions at 37°C for 24–48 hours.

**Interpretation**
*   **Positive Result:** An enhanced arrowhead-shaped zone of hemolysis forms at the junction of the two streaks, pointing toward the test organism.
*   **Negative Result:** No synergistic hemolysis occurs.

**Clinically Important Positive Organisms**
*   [[Clostridium perfringens]] (an anaerobic, spore-forming, gram-positive bacillus responsible for [[Clostridium Perfringens#Gas Gangrene|gas gangrene]] and [[food poisoning]]).

> [!warning] Diagram Alert
> Illustration of a blood agar plate incubated under anaerobic conditions. A vertical streak of Streptococcus agalactiae is crossed perpendicularly by a streak of Clostridium perfringens. An arrowhead-shaped zone of enhanced hemolysis is visible, pointing toward the C. perfringens line.

---

### Comparison of CAMP and Reverse CAMP Tests

| Feature | CAMP Test | Reverse CAMP Test |
| :--- | :--- | :--- |
| **Primary Target Organism** | Streptococcus agalactiae, Listeria monocytogenes | Clostridium perfringens |
| **Known Indicator Organism** | Staphylococcus aureus | Streptococcus agalactiae |
| **Synergistic Factors Involved** | CAMP factor + beta-lysin | alpha toxin + CAMP factor |
| **Incubation Environment** | Aerobic (with or without CO2) | Anaerobic |
| **Characteristic Finding** | Arrowhead/butterfly hemolysis pointing to the target organism | Arrowhead hemolysis pointing to the target organism |

---

### Quick Recall Mnemonic

**"CAMP marks the Neonatal CAMPers"**
*   **C**AMP positive organisms are the classic causes of neonatal sepsis/meningitis:
*   **A**galactiae (Streptococcus agalactiae / Group B strep)
*   **M**onocytogenes (Listeria monocytogenes)

**"Reverse the Gas"**
*   **Reverse** CAMP test identifies the organism that causes **Gas** gangrene (Clostridium perfringens).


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
