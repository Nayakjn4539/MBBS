---
status: pending
tags: []
subject: Pathology
topic: Gram-Positive Bacterial Infections
up: 275
---

### Enterococcal Infections

Enterococci are important gram-positive bacteria that represent a significant cause of both localized and systemic human disease. While historically grouped with other organisms, they possess distinct clinical and pathological characteristics, most notably their intrinsic and acquired resistance patterns.

#### Microbiology and Morphology
*   **Microscopic Appearance:** Enterococci are gram-positive cocci that characteristically grow in pairs and chains.
*   **Diagnostic Challenge:** Because of their cellular arrangement in pairs and chains, they are morphologically difficult to distinguish from streptococci using a simple Gram stain. 

> [!warning] Diagram Alert
> Gram stain flowchart demonstrating differentiation of gram-positive cocci in chains/pairs (Streptococci vs. Enterococci) based on biochemical tests

#### Clinical Pathology and Associated Diseases
Enterococci are responsible for several significant infections, primarily targeting the genitourinary and cardiovascular systems.

**1. [[Infective Endocarditis]]**
*   Enterococci are a major bacterial cause of infective endocarditis.
*   They typically seed and infect native cardiac valves that have been previously damaged or are otherwise abnormal.
*   The pathogenesis involves transient bacteremia that allows the organism to adhere to the compromised endocardial surface.

**2. Urinary Tract Infections**
*   They are a significant and common cause of urinary tract infections.

**3. [[Septic Shock]]**
*   Along with other common gram-positive bacteria (such as *Staphylococcus aureus* and *Streptococcus pneumoniae*), enterococci can trigger severe systemic inflammatory response syndrome and profound septic shock.
*   This occurs due to widespread endothelial activation and peripheral vasodilation triggered by the infection.

#### Antimicrobial Resistance
A defining and highly problematic feature of enterococci in clinical practice is their resistance to therapy.
*   They are notably resistant to commonly used antibiotics, making the management of enterococcal infections (especially endocarditis and sepsis) particularly challenging for clinicians.

---

### Summary Table: Enterococcal Infections

| Feature | Description |
| :--- | :--- |
| **Bacterial Class** | Gram-positive cocci |
| **Morphology** | Grow in pairs and chains; mimics streptococci |
| **Major Diseases** | Infective endocarditis, urinary tract infections, septic shock |
| **Clinical Concern** | High resistance to commonly used antibiotics |

---

### Mnemonic for Enterococcus
To remember the key high-yield exam points for Enterococcus, remember the word **SURE**:
*   **S**eptic shock (can trigger it)
*   **U**rinary tract infections
*   **R**esistant to antibiotics
*   **E**ndocarditis (especially on previously damaged valves)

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
