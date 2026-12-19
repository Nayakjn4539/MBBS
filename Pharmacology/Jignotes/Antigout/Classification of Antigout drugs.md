---
status: pending
tags: []
subject: Pharmacology
topic: Antigout
up: 195
---

# Classification of Antigout drugs

### 1. Drugs for Acute Gout
The primary therapeutic aim during an acute attack is to **decrease inflammation** and provide prompt pain relief.

*   **NSAIDs (Nonsteroidal Anti-inflammatory Drugs)**
    *   **[[Indomethacin]]**: Considered the Drug of Choice (DOC) for acute gout flares.
*   **Mitotic Poisons / Alkaloids**
    *   **Colchicine**: Acts as an alternative to NSAIDs. Its mechanism of action involves the inhibition of **[[microtubules]]**, which subsequently inhibits the **chemotaxis** of leukocytes into the affected joint.

### 2. Drugs for Chronic Gout (Hyperuricemia)
The primary therapeutic aim in chronic gout is to **decrease serum [[Uric Acid Synthesis Inhibitors|uric acid]] (UA)** levels to prevent recurrent attacks and joint damage. These are sub-classified based on their mechanism of action:

#### A. Xanthine Oxidase Inhibitors (Uricostatic Drugs)
These agents act by inhibiting the enzyme **xanthine oxidase**, thereby preventing the synthesis of **uric acid**.
*   **Allopurinol**: The Drug of Choice (DOC) for chronic gout.
*   **Oxypurinol**: An active metabolite of allopurinol; it is indicated if the patient develops severe hypersensitivity reactions like **[[Stevens-Johnson syndrome]] (SJS)** with allopurinol.
*   **Febuxostat**: The most effective drug in this class; serves as a potent alternative to allopurinol.

#### B. [[Uricosuric Drugs]]
These agents target the renal handling of **uric acid** by increasing its renal excretion.
*   **Probenecid**: An oral agent used to promote uric acid clearance.

#### C. Uricolytic Drugs (Uric Acid Oxidases)
These drugs are enzymes that oxidize **uric acid** into a highly soluble and easily excretable compound called **allantoin**.
*   **Pegloticase**: A recombinant **uricase** enzyme coupled with methoxy polyethylene glycol (mPEG) to prolong its presence in the body. It is administered via i.v. infusion every 2 weeks and is reserved for rare cases of refractory, symptomatic gout.

### Summary Table: Classification of Antigout Drugs

| Category | Aim | Drug Class | Examples |
| :--- | :--- | :--- | :--- |
| **Acute Gout** | Decrease inflammation | **NSAIDs** | **Indomethacin** (DOC) |
| | | **Alkaloids** | **Colchicine** |
| **Chronic Gout** | Decrease **uric acid** | **Xanthine Oxidase Inhibitors** | **Allopurinol** (DOC), **Oxypurinol**, **Febuxostat** |
| | | **Uricosuric Drugs** | **Probenecid** |
| | | **Uricolytic Drugs** | **Pegloticase** |

> [!warning] Diagram Alert
> Flowchart depicting the classification of Antigout drugs divided into Acute and Chronic management, branching into their respective sub-classes and drug examples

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
