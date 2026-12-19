---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 377
---

# Raynaud Phenomenon

### Definition
*   **Raynaud phenomenon** is a functional **vasospastic disorder** characterized by an exaggerated **vasoconstriction** of **small arteries** and **arterioles**.
*   It is *not* a true **[[vasculitis]]**.
*   It most commonly affects the extremities, particularly the **fingers** and **toes** (hands and feet), but can occasionally involve the **nose**, **earlobes**, or **lips**.

### Etiopathogenesis
*   **Primary Raynaud Phenomenon (Raynaud Disease):** Idiopathic, occurring mostly in young, otherwise healthy females. The exact cause is unknown, but it is believed to be mediated by **autonomic stimulation** of the affected vessels leading to vascular hyperreactivity.
*   **Secondary Raynaud Phenomenon:** Occurs secondary to other underlying systemic disorders (e.g., **[[systemic sclerosis]]**, **[[systemic lupus erythematosus]]**, **[[atherosclerosis]]**, or **Buerger disease**).
*   **Triggers:** The vasospastic ischemic episodes are primarily provoked by exposure to **cold temperatures** or **emotional stress**. Other contributing factors can include **trauma**, **Functional Organization Of The Human Body And Control Of Internal Environment**, and certain **drugs**.

### Clinical Features
*   Patients present with paroxysmal attacks of discoloration in the affected digits. 
*   **Classic Color Changes:** The involved digits characteristically display a sequence of color changes reflecting the underlying haemodynamic derangements:
    1.  **Pallor (White):** Initial phase due to severe **arterial ischaemia** and central **vasoconstriction**.
    2.  **Cyanosis (Blue):** Intermediate phase due to **tissue hypoxia** and **venostasis** (stagnant blood flow).
    3.  **Erythema/Redness (Red):** Late phase due to reactive **hyperaemia** and proximal **vasodilation** as the vasospasm resolves and blood flow returns.

> *Mnemonic for the sequence of color changes over time:* 
> **W**hite, **B**lue, **R**ed (**W**e **B**eat **R**aynaud's!) 
> *   **W**hite = Ischemia (Pallor)
> *   **B**lue = Venostasis (Cyanosis)
> *   **R**ed = Hyperemia (Erythema)

*(Note: During an active attack, the digits may simultaneously show a "red, white, and blue" pattern from most proximal to most distal, correlating with proximal vasodilation, central vasoconstriction, and distal cyanosis.)*

*   In severe or long-standing cases, the restricted blood flow can lead to **ulceration** and **[[tissue necrosis]]** of the digits, although true **[[gangrene]]** is rare.

### Morphology
*   Usually, there are no structural pathologic changes observed in the affected vessels, especially in the early stages or in primary disease.
*   In chronic, long-standing cases, the vessels may eventually develop **endothelial proliferation** and **intimal thickening**.

> [!warning] Diagram Alert
> A flowchart or visual representation of a hand demonstrating the classic color changes of Raynaud Phenomenon (White/Pallor -> Blue/Cyanosis -> Red/Erythema) along with their corresponding pathophysiological mechanisms (Ischaemia -> Venostasis -> Reactive Hyperaemia).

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
