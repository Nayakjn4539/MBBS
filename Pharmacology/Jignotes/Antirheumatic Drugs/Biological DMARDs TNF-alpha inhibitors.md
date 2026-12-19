---
status: pending
tags: []
subject: Pharmacology
topic: Antirheumatic Drugs
up: 190
---

### Biological DMARDs: TNF-alpha Inhibitors

Biological DMARDs targeting tumor necrosis factor-alpha ([[Biological DMARDs TNF-alpha inhibitors|TNF-alpha]]) play a major role in the management of severe inflammatory and autoimmune conditions. These agents specifically bind to and neutralize TNF-alpha, a primary proinflammatory cytokine produced by [[macrophages]] and [[T cells]] that mediates joint damage and tissue inflammation. 

> [!warning] Diagram Alert
> Flowchart demonstrating the role of TNF-alpha in the inflammatory cascade and the precise blockade points by various monoclonal antibodies and fusion proteins

#### Key Drugs in the Class

*   **[[Infliximab]]**: A chimeric monoclonal antibody consisting of 25% mouse and 75% human peptide sequences. It binds and neutralizes both soluble and membrane-bound TNF-alpha. It is administered via slow intravenous infusion every 4 to 8 weeks.
*   **[[Adalimumab]]**: A fully humanized monoclonal antibody that neutralizes TNF-alpha. It is administered via subcutaneous injection.
*   **Golimumab**: Another fully humanized monoclonal antibody administered via subcutaneous injection.
*   **Certolizumab pegol**: A humanized Fab fragment bound to a polyethylene glycol polymer (PEGylated) to increase its serum half-life. It is administered via subcutaneous injection.
*   **[[Etanercept]]**: A recombinant fusion protein combining the TNF-receptor with the Fc portion of human IgG1. It acts as a decoy receptor, binding to TNF-alpha and preventing it from activating TNF receptors on target cells. Administered via subcutaneous injection.

**Mnemonic to remember TNF-$\alpha$ Inhibitors:**
**CAGE-I**
*   **C**ertolizumab
*   **A**dalimumab
*   **G**olimumab
*   **E**tanercept
*   **I**nfliximab

#### Therapeutic Indications

*   **[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] (RA)**: Used for persistent moderate-to-severe disease activity, especially in rapidly progressing cases or when conventional therapy fails. 
*   **[[Inflammatory bowel disease]] (IBD)**: Infliximab, adalimumab, and certolizumab pegol are utilized for moderate-to-severe [[Crohn's disease]], including fistulizing disease. Infliximab, adalimumab, and golimumab are approved for both acute and chronic treatment of moderate-to-severe [[ulcerative colitis]].

#### Adverse Effects & Toxicities

The suppression of the immune system by TNF-$\alpha$ blockade leads to several potentially severe adverse effects:
*   **[[AIDS#Opportunistic Infections|Opportunistic infections]]**: Increased susceptibility to upper respiratory infections and other severe infections.
*   **Reactivation of dormant infections**: Significant risk of reactivating dormant [[tuberculosis]] or [[Acute viral Hepatitis|viral hepatitis]]. Testing for latent tuberculosis (e.g., using a purified protein derivative) is mandatory prior to initiating therapy.
*   **Administration reactions**: Acute infusion reactions (fever, chills, [[urticaria]], bronchospasm, and rarely [[anaphylaxis]]) or serum sickness-like reactions can occur, predominantly with infliximab. Localized pain, redness, itching, and swelling commonly occur at subcutaneous injection sites with etanercept.
*   **Cardiovascular toxicity**: Associated with the worsening of [[Heart failure|congestive heart failure]] (CHF). These agents are strictly contraindicated in patients with severe congestive heart failure.
*   **Autoimmune and Neurological effects**: Can induce the formation of antinuclear antibodies and anti-DNA antibodies, potentially resulting in drug-induced lupus. They are also associated with a multiple sclerosis-like syndrome.
*   **Malignancy**: There is a possible increased incidence of [[non-Hodgkin lymphoma]] and nonmelanoma skin cancer.

#### Important Clinical Considerations

*   **Combination Therapy**: Biological DMARDs are frequently co-administered with [[methotrexate]]. This combination provides a synergistic anti-inflammatory action and crucially decreases the formation of neutralizing antibodies against the biologic agent (a prominent issue with the chimeric structure of infliximab).
*   **Immunogenicity**: Because adalimumab and certolizumab pegol are humanized, there is a lower chance of the patient developing an immune response against the drug itself compared to infliximab.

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
