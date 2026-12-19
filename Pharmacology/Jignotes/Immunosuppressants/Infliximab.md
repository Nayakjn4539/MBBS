---
status: pending
tags: []
subject: Pharmacology
topic: Immunosuppressants
up: 1331
---

# Infliximab

### Overview and Mechanism of Action

Infliximab is a chimeric monoclonal antibody composed of 25% mouse and 75% human protein components. It acts as a potent immunosuppressant and anti-inflammatory agent by binding to and neutralizing Tumor Necrosis Factor-alpha (TNF-α). 

*   **Target Binding:** It neutralizes both soluble and membrane-bound TNF-α, preventing this pro-inflammatory cytokine from interacting with its p55 and p75 receptors. 
*   **Cellular Effects:** Because it has an IgG1 Fc portion, infliximab is able to activate complement-dependent cytotoxicity upon binding to membrane-bound TNF-α. 

> [!warning] Diagram Alert
> flowchart showing the mechanism of infliximab binding to soluble and membrane bound tumor necrosis factor alpha thereby preventing receptor activation and triggering complement dependent cytotoxicity

### Clinical Indications

Infliximab is utilized in the management of severe, chronic inflammatory and [[autoimmune diseases]] where traditional therapies have failed:
*   **[[Crohn's disease]]:** Approved for acute and chronic treatment of moderate-to-severe disease, including fistulizing disease that is resistant to conventional therapies.
*   **[[Ulcerative colitis]]:** Used for the induction and maintenance of remission in moderate-to-severe cases.
*   **[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]:** Used to suppress the systemic manifestations of the disease.

### Pharmacokinetics and Administration

*   **Route:** It is administered exclusively via intravenous infusion.
*   **Dosage for [[Inflammatory Bowel Disease]]:** Induction therapy is typically given at an initial dose of 5 mg/kg, with subsequent doses at weeks 2 and 6, followed by maintenance doses of 5 mg/kg every 8 weeks. 
*   **Dosage for Rheumatoid arthritis:** Usually infused at 3–5 mg/kg every 4–8 weeks.
*   **Half-life:** The plasma half-life is approximately 8 to 10 days. 
*   **Clearance:** The clearance rate of the drug increases in patients who develop anti-infliximab antibodies. Intermittent dosing with prolonged intervals allows for near-complete clearance between administrations.

### Adverse Effects and Toxicities

The blockade of TNF-α disrupts crucial host defense mechanisms, leading to several significant adverse effects:

1.  **Infections:** There is a heavily increased susceptibility to severe infections, particularly respiratory infections and opportunistic infections. A major concern is the potential reactivation of latent [[tuberculosis]] with subsequent dissemination.
2.  **Infusion Reactions:** Both acute reactions (manifesting as fever, chills, [[urticaria]], bronchospasm, and rarely [[anaphylaxis]]) and subacute reactions (serum sickness-like reactions) may develop following the intravenous infusion.
3.  **Cardiac Effects:** Worsening of [[Heart failure|congestive heart failure]] (CHF) has been noted.
4.  **Immunogenicity:** Being a chimeric antibody, patients can form anti-infliximab antibodies, which decreases its clinical efficacy. 
5.  **Malignancies:** There is concern regarding a possible increased incidence of [[non-Hodgkin lymphoma]] and nonmelanoma skin cancer, though a definitive causal role is still debated.
6.  **Autoimmune manifestations:** The development of antinuclear antibodies, drug-induced lupus, and a multiple sclerosis-like syndrome have occasionally been reported.

### Contraindications and Monitoring

| Condition | Precaution / Management |
| :--- | :--- |
| **Latent Tuberculosis** | The FDA mandates that all candidates must be tested for latent tuberculosis using a purified protein derivative (PPD) test or interferon-gamma release assay prior to starting therapy. Patients testing positive must be treated prophylactically with anti-tubercular therapy. |
| **Congestive Heart Failure** | Absolute contraindication in patients with severe congestive heart failure. |
| **Concurrent Immunosuppression** | Coadministration with [[glucocorticoids]] minimizes the formation of anti-infliximab antibodies but significantly enhances the overall risk of severe infections. |

### Drug Interactions

*   **[[Methotrexate]] (Mtx):** Infliximab is usually combined with methotrexate in clinical practice. This combination produces a synergistic anti-inflammatory action, improves the overall therapeutic response, and decreases the formation of neutralizing anti-infliximab antibodies.

### Mnemonic for Quick Recall

To remember the key high-yield facts for your pharmacology exams, use the acronym **INFLIXIMAB**:

*   **I**nfusion reactions (chills, fever, urticaria)
*   **N**eutralizes TNF-α
*   **F**istulizing Crohn's disease
*   **L**atent Tuberculosis reactivation (always screen first!)
*   **I**mmunogenicity (forms antibodies against itself)
*   **X**-chimeric (contains mouse and human components)
*   **I**nfections (opportunistic & respiratory)
*   **M**ethotrexate combination is preferred
*   **A**void in severe Congestive Heart Failure
*   **B**owel disease (ulcerative colitis & Crohn's disease)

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
