---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 505
---

### COMPLEMENT SYSTEM

The complement system is a crucial component of both [[innate immunity]] and [[acquired immunity]]. It is a collective term for a complex system of about 20 [[plasma proteins]] (many of which are enzyme precursors) normally present in the blood and tissue spaces. Its primary role is to "complement" or enhance the actions of [[antibodies]] and phagocytic cells in neutralizing and destroying pathogens, removing damaged cells, and promoting [[inflammation]].

#### Components of the Complement System
*   **Principal Proteins:** The major actors in this system are 11 proteins designated **C1 through C9**, **Factor B**, and **Factor D**.
*   **State of Circulation:** These proteins circulate in the plasma as inactive proenzymes. Upon activation, they trigger an amplified cascade of sequential enzymatic reactions.

#### Pathways of Complement Activation
The complement cascade can be activated via three primary pathways:

> [!warning] Diagram Alert
> Flowchart illustrating the pathways of activation of the complement system: Classical, Alternative, and Mannose-binding Lectin pathways

1. **Classical Pathway**
   *   **Trigger:** Initiated by an **antigen-antibody reaction**.
   *   **Mechanism:** When an [[antibody]] binds with a specific [[antigen]], a reactive site on the constant (Fc) portion of the antibody becomes uncovered/activated. 
   *   **Cascade Initiation:** This exposed site binds directly with the C1 molecule, setting into motion a cascade of sequential reactions beginning with the activation of the proenzyme C1. From a small initial trigger, an extremely large, amplified reaction occurs.

2. **Alternative Pathway**
   *   Functions as a key part of innate immunity and is activated directly by microbial surfaces and their components, independent of antibodies. 

3. **Mannose-binding Lectin Pathway**
   *   **Trigger:** Initiated when the plasma protein lectin binds to specific mannose groups present on the surface of bacteria.
   *   **Mechanism:** This binding directly activates the complement proteins to start the cascade.

#### Functions of the Complement System
The multiple end products formed during the complement cascade exert several critical effects that protect body tissues from invading organisms or toxins:

*   **Opsonization and [[Phagocytosis]]:** Complement proteins coat the surfaces of invading microorganisms. This process (opsonization) makes the pathogens highly susceptible to engulfment and destruction by phagocytic cells like [[macrophages]] and [[Leukocyte Classification#Neutrophils|neutrophils]].
*   **Link Between Innate and Acquired Immunity:** The complement system actively stimulates and activates [[B cells]], serving as an essential bridge connecting non-specific innate immune responses with specific acquired immune responses.
*   **Clearance of Cellular Debris:** Following [[apoptosis]] (programmed cell death), complement proteins bind to the remnants and assist the immune system in safely disposing of the cellular debris.
*   **Promotion of Inflammation:** Various byproducts of the complement cascade stimulate local inflammatory responses, which help to isolate and eliminate the source of infection.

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
