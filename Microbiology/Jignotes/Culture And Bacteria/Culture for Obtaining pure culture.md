---
status: pending
tags: []
subject: Microbiology
topic: Culture And Bacteria
up: 57
---

# Culture for Obtaining pure culture

### Methods of Isolating Bacteria in Pure Culture

Obtaining a pure culture is a fundamental step in diagnostic bacteriology to isolate a specific bacterial pathogen from a clinical specimen containing a mixture of microorganisms. Several techniques are employed to achieve this:

#### 1. Surface Plating (Streak Culture)
This is the most routinely used method in the laboratory for bacterial isolation.
*   **Procedure**: A platinum wire loop or nichrome wire loop is sterilized in a flame, cooled, and used to smear a loopful of the specimen onto the surface of a solid agar plate. 
*   **Mechanism**: The specimen is streaked in multiple quadrants. With intermittent flaming of the loop between streaks, the inoculum is progressively thinned out.
*   **Result**: After incubation, well-separated, individual bacterial colonies grow, each derived from a single bacterial cell.

> [!warning] Diagram Alert
> Scheme of the streaking pattern on an agar plate showing isolated colonies in the final quadrant

#### 2. Use of Selective Media and Enrichment Broths
This method is employed for isolating pathogens from specimens heavily contaminated with [[normal microbial flora]] (e.g., feces, sputum).
*   **Mechanism**: These media contain specific inhibitory substances (like antibiotics or [[bile salts]]) that suppress the growth of unwanted commensal bacteria while providing nutrients that favor the growth of the targeted pathogenic bacteria.

#### 3. Pre-treatment of Clinical Specimens
Sometimes, specimens are treated with chemicals before culturing to eliminate contaminating flora.
*   **Mechanism**: Suitable bactericidal substances are used to selectively kill unwanted bacteria without harming the target organism.
*   **Example**: The concentration and decontamination of a sputum sample using 4% sodium hydroxide (NaOH) (Petroff's method) before culturing for *[[Mycobacterium tuberculosis]]*.

#### 4. Heating of Liquid Media
This physical method exploits the heat-resistance properties of certain bacteria.
*   **Mechanism**: The specimen or liquid medium is heated to 80°C. 
*   **Result**: The heat destroys all vegetative forms of bacteria, but allows [[Spores#Bacterial Spores|bacterial spores]] to survive.
*   **Example**: Isolation of spore-bearing *[[Clostridium tetani]]* or *Bacillus species* from contaminated sources like soil or dust.

#### 5. Anaerobiosis
This technique is used to separate bacteria based on their oxygen requirements.
*   **Mechanism**: By incubating the inoculated plates under strict anaerobic conditions (using systems like an anaerobic jar or anaerobic glove box), obligate aerobes fail to grow, allowing the successful isolation of anaerobes in pure culture.

#### 6. [[Animal Inoculation]] (Biological Methods)
This *in vivo* method is highly selective but is less commonly used today due to ethical considerations.
*   **Mechanism**: A mixed bacterial suspension is inoculated into susceptible laboratory animals (such as mice or guinea pigs). 
*   **Result**: Only the pathogenic bacteria will multiply and produce disease lesions in the animal, while non-pathogenic bacteria are destroyed by the animal's immune system. The pure pathogen can then be recovered from the animal's blood or tissues (e.g., [[spleen]], heart blood).
*   **Example**: Separating *[[Bacillus anthracis]]* from other non-pathogenic aerobic spore-bearing bacilli by inoculation into guinea pigs.

#### 7. Pour Plate Method
*   **Procedure**: The original liquid sample is subjected to serial dilutions to significantly thin out the bacterial population. 
*   **Mechanism**: The diluted samples are mixed with molten, warm agar and poured into sterile Petri dishes.
*   **Result**: Upon solidification and incubation, isolated cells grow into distinct colonies. Surface colonies appear circular, while subsurface colonies embedded within the agar appear lenticular (lens-shaped).

---

**Mnemonic to remember methods for obtaining pure cultures:**
**"P**lease **S**ave **S**ome **H**eated **A**nimals**"**
*   **P** - Pour plate method
*   **S** - Surface plating
*   **S** - Selective media / Specimen pre-treatment
*   **H** - Heating of liquid media
*   **A** - Anaerobiosis & Animal inoculation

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
