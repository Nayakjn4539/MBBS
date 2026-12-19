---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 505
---

# Difluoromethyl Ornithine

### Difluoromethylornithine (DFMO)

Difluoromethylornithine, also known as **Eflornithine**, is a critical pharmacological agent in biochemistry and pharmacology, primarily known for its role as an enzyme inhibitor in polyamine synthesis. 

#### Mechanism of Action
*   **Target Enzyme:** DFMO specifically targets and inhibits ornithine decarboxylase (ODC).
*   **Type of Inhibition:** It acts via **[[suicide inhibition]]** (also known as mechanism-based inactivation or irreversible competitive inhibition).
*   **Biochemical Process:** The inhibitor binds to the active site of the enzyme and is converted by the normal catalytic mechanism into a highly reactive intermediate. This intermediate then covalently binds to the enzyme, irreversibly destroying its activity.
*   **Coenzyme Involvement:** The targeted enzyme, ornithine decarboxylase, is a pyridoxal phosphate (PLP)-dependent enzyme.

> [!warning] Diagram Alert
> Flowchart illustrating the inhibition of Ornithine Decarboxylase by DFMO, blocking the conversion of Ornithine to Putrescine in the polyamine synthesis pathway

#### Biochemical Context: Polyamine Synthesis Pathway
[[Polyamines]] (such as [[spermine]], [[spermidine]], and [[putrescine]]) are essential organic cations involved in highly active cellular processes like DNA packaging, cell growth, and proliferation. 

1.  **Precursors:** Polyamines are derived from the amino acids [[methionine]] and ornithine.
2.  **Rate-Limiting Step:** The very first step in polyamine synthesis is the decarboxylation of ornithine to form putrescine.
3.  **Enzymatic Blockade:** By irreversibly inhibiting ornithine decarboxylase, DFMO rapidly halts the production of putrescine, thereby depleting the cell of its downstream polyamines and arresting rapid cellular proliferation.

#### Clinical Applications of DFMO
Because it effectively halts cellular growth by depleting polyamines, DFMO has unique and targeted clinical uses:
*   **Hair Growth Retardant:** DFMO is used as a topical application to inhibit unwanted facial hair growth. It has proven to be particularly effective in postmenopausal women as an effective hair growth inhibiting agent.
*   **Antiparasitic / Antineoplastic Target:** Because rapidly dividing cells (like parasites or hair follicles) are highly dependent on polyamines, ornithine decarboxylase serves as a powerful target for pharmaceutical agents to stop hyperproliferation.

#### Comparison Table: Examples of Suicide Inhibition
| Drug / Agent | Target Enzyme | Clinical Consequence / Use |
| :--- | :--- | :--- |
| **Difluoromethylornithine (DFMO)** | Ornithine decarboxylase | Hair growth retardant, limits polyamine synthesis. |
| **Allopurinol** | Xanthine oxidase | Reduces [[Uric Acid Synthesis Inhibitors\|uric acid]] production (used in gout). |
| **[[Aspirin#Aspirin\|Aspirin]]** | Cyclooxygenase (COX) | Anti-inflammatory, reduces prostaglandin synthesis. |

***

**Mnemonic to Remember DFMO's Function:**
**DFMO** = **D**eclines **F**ormation of **M**ore **O**rnithine-products! 
*(Reminds you that it targets Ornithine Decarboxylase to stop polyamine products).*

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
