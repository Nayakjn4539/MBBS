---
status: pending
tags: []
subject: Microbiology
topic: Normal Human Microbiota
up: 325
---

# Probiotics

### **Definition of Probiotics**
Probiotics are live microorganisms which, when administered in adequate amounts, confer a health benefit on the host. They primarily function by replenishing or supporting the normal flora (indigenous microbiota) of the human body, particularly within the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. 

### **Composition and Formulations**
Probiotics are therapeutically formulated to deliver high concentrations of beneficial microbes. 
*   **Pharmaceutical Forms:** They are most commonly available in the form of a capsule or sachet.
*   **Microbial Content:** They consist of a carefully selected mixture of beneficiary bacteria and yeasts that naturally reside in the human intestinal flora.

**Common Examples of Probiotic Microorganisms**

| Microbial Classification | Scientific Name |
| :--- | :--- |
| **Bacteria** | *Bacillus coagulans* |
| **Bacteria** | *Bifidobacterium longum* |
| **Bacteria** | *Lactobacillus acidophilus* |
| **Yeast** | *Saccharomyces boulardii* |

### **Clinical Indications and Therapeutic Uses**
The administration of probiotics has proven highly beneficial in the management and treatment of a variety of gastrointestinal diseases and dysbioses.

**Major Clinical Uses include:**
*   Management of acute and chronic gastroenteritis of diverse etiologies.
*   Prevention and treatment of antibiotic-associated diarrhea (often linked to *[[Clostridium difficile]]* overgrowth).
*   Alleviation of symptoms associated with [[lactose intolerance]].
*   Symptomatic relief in [[irritable bowel syndrome]] (IBS) and non-specific colitis.
*   Prevention of [[necrotizing enterocolitis]] in premature infants.
*   Adjunctive therapy for the eradication of *[[Helicobacter pylori]]* infection.

> **Mnemonic for Probiotic Indications:**
> To remember the conditions treated by probiotics, think of an **A.C.H.I.N.G.** belly:
> *   **A** – **A**ntibiotic-associated diarrhea
> *   **C** – **C**olitis and IBS
> *   **H** – ***H**elicobacter pylori* infection
> *   **I** – **I**ntolerance to lactose
> *   **N** – **N**ecrotizing enterocolitis
> *   **G** – **G**astroenteritis

### **Probiotics vs. Prebiotics**
While probiotics introduce live organisms into the gut, prebiotics serve an entirely different but complementary function in maintaining the [[normal microbial flora]].

*   **Prebiotics** are dietary, non-digestible fibers.
*   They act as a selective substrate (food source) that stimulates the growth and metabolic activity of commensal microorganisms.
*   By nourishing the native normal flora, they exert a beneficial physiological effect on the host indirectly.

**Comparison Table: Probiotics vs. Prebiotics**

| Feature | Probiotics | Prebiotics |
| :--- | :--- | :--- |
| **Nature of Substance** | Live microorganisms (Bacteria and Yeasts) | Non-digestible dietary fibers |
| **Mechanism of Action** | Directly repopulate and balance the [[Intestinal Bacterial Flora\|intestinal flora]] | Stimulate the growth/activity of existing commensal microorganisms |
| **Health Benefit Delivery** | Direct effect on the host | Indirect effect on the host |

> [!warning] Diagram Alert
> Flowchart demonstrating the synergistic mechanism of prebiotics serving as a nutritional substrate for orally administered probiotics, working together to establish a healthy gut microbiome and outcompete pathogenic bacteria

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
