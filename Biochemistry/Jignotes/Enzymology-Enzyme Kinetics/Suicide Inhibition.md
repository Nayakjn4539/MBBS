---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology-Enzyme Kinetics
up: 122
---
# Suicide Inhibition

Suicide inhibition (also widely known as **mechanism-based inactivation**) is a highly specialized and medically vital form of irreversible inhibition. In this process, an inhibitor makes use of the enzyme's own catalytic reaction mechanism to bring about its irreversible inactivation. The enzyme literally "commits suicide" by participating in its own destruction. 

### Key Characteristics
*   **Initial Inactivity:** The inhibitor is typically a structural analogue of the normal substrate and is relatively **unreactive** in its original form. 
*   **Active Site Binding:** It binds specifically to the [[active site]] of the target enzyme.
*   **Enzymatic Conversion:** The enzyme catalyzes the first few steps of its normal biochemical pathway on the inhibitor.
*   **Reactive Intermediate Formation:** The catalytic action of the enzyme converts the initially unreactive inhibitor into a **highly reactive intermediate**.
*   **Irreversible Covalent Bonding:** This newly generated reactive species immediately forms a strong, irreversible covalent bond with a functional group (like a serine residue) at the active site, permanently inactivating the enzyme.

> [!warning] Diagram Alert
> Flowchart showing the sequence of Suicide Inhibition: Unreactive Inhibitor binds to Enzyme -> Enzyme attempts catalysis -> Formation of highly Reactive Intermediate -> Irreversible Covalent Bonding -> Permanent Enzyme Inactivation

### Mechanism of Action 
The sequential mechanism can be summarized as follows:
1.  **E + I ⇌ EI** (Reversible binding of the unreactive inhibitor to the enzyme)
2.  **EI → EI*** (Enzyme catalyzes the conversion of the inhibitor into a highly reactive intermediate)
3.  **EI* → E-I** (Irreversible covalent modification of the enzyme, rendering it permanently inactive)

---

### Clinically Important Suicide Inhibitors

Many pharmacologically significant drugs act through suicide inhibition. These agents are particularly effective because of their high specificity; the drug only becomes toxic/reactive when acted upon by the exact target enzyme.

| Drug / Inhibitor | Target Enzyme | Clinical Application / Mechanism |
| :--- | :--- | :--- |
| **Allopurinol** | Xanthine oxidase | Used to treat gout and [[Gout and Hyperuricemia\|hyperuricemia]]. The enzyme oxidizes allopurinol into alloxanthine (oxypurinol), which is a much more potent inhibitor that remains tightly and irreversibly bound to the enzyme's active site. |
| **[[Aspirin#Aspirin\|Aspirin]]** | Cyclooxygenase (COX) | Used as an anti-inflammatory agent. Aspirin acetylates a serine residue in the active center of the enzyme, irreversibly blocking the synthesis of [[prostaglandins]] and [[thromboxanes]]. |
| **[[5-Fluorouracil]]** (5-FU) | Thymidylate synthase | A potent anti-cancer drug. The enzyme attempts to methylate the drug as if it were a normal pyrimidine substrate, resulting in a covalent complex that halts [[DNA Replication\|DNA synthesis]]. |
| **[[Antibacterials that Inhibit Cell Wall Synthesis\|Penicillin]]** | Bacterial transpeptidase | An antibiotic. The bacterial enzyme mistakenly accepts the beta-lactam ring of penicillin, which covalently binds to and inactivates the enzyme, preventing bacterial cell wall synthesis. |
| **[[Disulfiram]]** (Antabuse) | Aldehyde dehydrogenase | Used in the management of alcohol dependence. Causes the accumulation of acetaldehyde when alcohol is consumed, leading to severe aversive symptoms. |
| **Difluoromethylornithine** (DFMO) | Ornithine decarboxylase | Used in the treatment of [[Trypanosomiasis-African Sleeping Sickness\|African sleeping sickness]] (caused by *[[Trypanosoma Brucei\|Trypanosoma]]*). The drug uses the enzyme's mechanism to displace a fluorine atom, forming a covalent complex that kills the parasite. |

### Advantages of Suicide Inhibitors in Pharmacology
*   *High Specificity:* Since the compound requires activation by the target enzyme's specific catalytic mechanism, off-target effects are minimized.
*   *Irreversibility:* Because the enzyme is permanently disabled, the physiological effect lasts until the cell synthesizes new enzyme molecules. 
*   *Low Toxicity:* The unactivated drug circulating in the bloodstream is generally unreactive and non-toxic.

> **Mnemonic for Suicide Inhibitors:**
> To remember the most heavily tested suicide inhibitors on exams, remember **"PAAD-5"**!
> *   **P** = **Penicillin** (Transpeptidase)
> *   **A** = **Aspirin** (Cyclooxygenase)
> *   **A** = **Allopurinol** (Xanthine oxidase)
> *   **D** = **Disulfiram** / **Difluoromethylornithine** (Aldehyde dehydrogenase / Ornithine decarboxylase)
> *   **5** = **5-Fluorouracil** (Thymidylate synthase)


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
