---
status: pending
tags: []
subject: Physiology
topic: Skeletal Muscle Contraction
up: 81
---

# Actin

### Structure and Composition of Actin

Actin is the primary structural protein comprising the **thin filaments** within the skeletal muscle sarcomere. 

*   **Monomeric Form:** The basic building block is **[[Actin|G-actin]]** (globular actin), which has a molecular weight of approximately 42,000 Da.
*   **Polymeric Form:** Multiple G-actin molecules polymerize to form a double-stranded helical structure known as **F-actin** (filamentous actin). 
*   **Size and Assembly:** Each F-actin filament is roughly 1 micrometer in length and contains about 300 to 400 G-actin molecules. 
*   **Active Sites:** Every single G-actin molecule possesses one active site (a myosin-binding site) where a myosin head can attach during [[Mechanism of Skeletal Muscle Contraction|muscle contraction]].

> [!warning] Diagram Alert
> Structure of the actin thin filament including G-actin monomers forming the F-actin helix, with superimposed tropomyosin and troponin complex

### Location and Organization within the Sarcomere

The highly organized arrangement of actin and [[myosin]] is responsible for the characteristic cross-striations of skeletal muscle.

*   **Anchoring:** The bases of the actin filaments are firmly inserted into the **Z disk** (or Z line). This attachment is mediated by the scaffolding protein **alpha-actinin**.
*   **Length Regulation:** The free ends of the actin filaments are capped and regulated by the protein **tropomodulin**.
*   **Banding Pattern:** 
    *   Actin filaments exclusively make up the lighter **I band** of the sarcomere.
    *   They extend outward from the Z disk and penetrate into the darker **A band**, where they interdigitate and overlap with the thick filaments (myosin).
    *   In a relaxed muscle fiber, the thin filaments do not reach the very center of the A band, leaving a lighter central region known as the **H band**.

### Associated Regulatory Proteins

Actin does not function alone; it is intimately associated with regulatory proteins that govern its interaction with myosin.

| Protein | Structure & Location | Function in Skeletal Muscle |
| :--- | :--- | :--- |
| **[[Tropomyosin]]** | Long filamentous protein (MW 70,000; length 40 nm) that wraps spirally around the F-actin double helix. | In the resting state, it physically covers the myosin-binding sites on the actin filament, preventing actin-myosin interaction. |
| **[[Cardiac troponins\|Troponin T]]** | Subunit of the troponin complex. | Binds the troponin complex directly to tropomyosin. |
| **Troponin I** | Subunit of the troponin complex. | Has a high affinity for actin and securely holds the tropomyosin over the active sites, **I**nhibiting the actin-myosin interaction. |
| **Troponin C** | Subunit of the troponin complex. | Contains binding sites for calcium ions. Initiates contraction when [[calcium]] binds. |

*Mnemonic to remember Troponin subunits:*
*   **T**roponin **T** ties to **T**ropomyosin.
*   **T**roponin **I** **I**nhibits actin-myosin binding.
*   **T**roponin **C** catches **C**alcium.

### Role in Muscle Contraction (Sliding Filament Theory)

Actin acts as the molecular "rope" that myosin pulls upon to generate tension and shorten the muscle fiber.

1.  **Initiation:** An [[action potential]] leads to an increase in cytosolic calcium inside the myocyte.
2.  **Receptor Binding:** Calcium ions bind to **Troponin C**.
3.  **Conformational Change:** This binding weakens the interaction of Troponin I with actin and causes the entire troponin complex to undergo a conformational shift.
4.  **Site Exposure:** The shift pulls **tropomyosin** deeper into the groove of the F-actin helix, exposing the active myosin-binding sites on the G-actin molecules.
5.  **Cross-Bridge Formation:** Energized myosin heads readily bind to the exposed sites on actin, forming a **cross-bridge**.
6.  **Power Stroke:** The release of adenosine diphosphate (ADP) and inorganic phosphate causes the myosin head to pivot (the power stroke), actively pulling the actin filament toward the center of the sarcomere (the M line).
7.  **Sarcomere Shortening:** As the actin filaments are pulled inward, the Z disks are drawn closer together, decreasing the length of the I band and H band, thus shortening the sarcomere and generating active tension. The actual length of the actin filaments themselves *does not change*.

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
