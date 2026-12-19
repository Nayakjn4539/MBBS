---
status: pending
tags: []
subject: Pharmacology
topic: Immunosuppressants
up: 1334
---

# Basiliximab

### Overview and Drug Class
Basiliximab is a specialized monoclonal antibody (as indicated by the suffix "*-mab*") used extensively in [[organ transplantation]]. It functions as an induction immunosuppressant and rejection immunosuppressant medication designed to prolong allograft survival. 

### Mechanism of Action
The mechanism of Basiliximab is highly targeted:
*   **Receptor Target:** It specifically binds to the CD25 receptor.
*   **Cellular Specificity:** Its action exclusively affects [[T Cells\|T-cells]]. It has absolutely no effect on [[B Lymphocytes|B-cells]].
*   **Functional Category:** It is classified as a nondepleting agent. Instead of destroying the immune cells, it blocks the necessary activation pathways to prevent the immune system from attacking the transplanted organ.

> [!warning] Diagram Alert
> mechanism of action showing Basiliximab binding to the CD25 receptor on a T-cell and blocking its activation

### Clinical Administration and Safety Profile
Because of its highly specific, non-depleting nature, Basiliximab has a highly favorable safety and administration profile compared to other induction agents:
*   **No Infusion Reactions:** Because it is a nondepleting agent, Basiliximab is not expected to cause cytokine release or subsequent infusion reactions. 
*   **No Premedication Required:** Unlike depleting agents (such as antithymocyte globulin, which requires pretreatment with [[acetaminophen]], [[diphenhydramine]], and [[Topical and Systemic Corticosteroids|corticosteroids]] to prevent chills, fever, and hypotension), Basiliximab does not require any premedication prior to administration.
*   **Therapeutic Regimen:** While it can be utilized in combination therapy with antithymocyte globulin, it is most commonly administered as a standalone agent for transplant induction.

### Summary Table: Basiliximab vs. Antithymocyte Globulin (Depleting Agents)

| Feature | Basiliximab | Antithymocyte Globulin |
| :--- | :--- | :--- |
| **Agent Type** | Nondepleting agent | Depleting agent |
| **Primary Target** | CD25 on T-cells | Multiple T-cell antigens |
| **Cytokine Release** | No | Yes |
| **Infusion Reactions** | Rare/Not expected | Common ([[fever]], chills, [[Postural Hypotension\|hypotension]]) |
| **Premedication Needed?**| No | Yes (corticosteroids, acetaminophen, diphenhydramine) |

### Easy to Remember Mnemonic
To remember the core high-yield exam facts about this drug, remember **BASIL**:
*   **B**inds specifically to CD25.
*   **A**ffects T-cells (and completely ignores B-cells).
*   **S**pares the patient from cytokine release and infusion reactions.
*   **I**nduction agent used for organ transplantation.
*   **L**acks the need for premedication.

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
