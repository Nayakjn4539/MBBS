---
status: pending
tags: []
subject: Pharmacology
topic: Antigout
up: 198
---

# Management of Acute Gout

### Acute Gout Management

#### Primary Therapeutic Goals
*   The main objective during an acute gouty flare is to rapidly decrease **[[inflammation]]** and alleviate **pain**. 

#### First-Line Pharmacotherapy
*   **Nonsteroidal Anti-inflammatory Drugs (NSAIDs)**:
    *   **[[Indomethacin]]**: Considered the drug of choice (DOC) for acute attacks.
    *   **Naproxen**: Another viable NSAID option to acutely reduce pain and inflammation.

#### Alternative and Adjunctive Agents
*   **Colchicine**:
    *   Used as a highly effective alternative or adjunct to NSAIDs.
    *   *Mechanism of Action*: It binds to and inhibits the polymerization of **[[microtubules]]**, which subsequently inhibits **chemotaxis** and prevents **granulocyte migration** into the inflamed joint space.
*   **Corticosteroids**:
    *   **Prednisone** represents a viable treatment option to acutely reduce inflammation and pain associated with acute attacks, especially if NSAIDs are contraindicated.

#### Important Clinical Caveats and Contraindications
*   **Probenecid**: This **uricosuric agent** is *not* indicated during acute gout flares. It is used long-term to lower serum urate levels to prevent future attacks, but it should **not** be started until after the complete resolution of an acute attack.
*   **Allopurinol**: 
    *   *Historical perspective*: It was customary to antecede Allopurinol therapy with Colchicine due to the belief that initiating Allopurinol could worsen acute attacks. 
    *   *Current practice*: It is now considered safe and routine to initiate Allopurinol during an acute attack, **provided** that NSAIDs and Colchicine are given concomitantly.

#### Summary Table: Drugs in Acute Gout

| Drug Class | Examples | Role in Acute Gout | Key Note / Mechanism |
| :--- | :--- | :--- | :--- |
| **NSAIDs** | Indomethacin, Naproxen | First-line / Drug of Choice | Rapidly decreases inflammation and pain. |
| **Mitotic Poisons** | Colchicine | Alternative / Adjunct | Inhibits microtubules and granulocyte migration. |
| **Corticosteroids** | Prednisone | Alternative / Adjunct | Suppresses acute inflammation. |
| **Uricosuric Agents** | Probenecid | **Contraindicated** for initiation | Do not start until the acute flare has resolved. |
| **Xanthine Oxidase Inhibitors** | Allopurinol | Conditional initiation | Safe to start *only* if NSAIDs and Colchicine are co-administered. |

> [!warning] Diagram Alert
> Flowchart showing the algorithm for the treatment of an acute gout flare, starting with NSAIDs, Colchicine, or Corticosteroids, and explicitly marking the contraindication of initiating Probenecid.

#### Mnemonic
To remember the viable treatment options for an acute gout flare, remember to **PINC** the inflammation:
*   **P** - **Prednisone**
*   **I** - **Indomethacin**
*   **N** - **Naproxen**
*   **C** - **Colchicine**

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
