---
status: pending
tags: []
subject: Pharmacology
topic: Immunosuppressants
up: 1329
---
# TNF alpha inhibitors

### Overview of TNF-$\alpha$ Inhibitors

Tumor necrosis factor-alpha ([[Biological DMARDs TNF-alpha inhibitors|TNF-alpha]]) is a potent pro-inflammatory cytokine involved in the mediation of the TH1 immune response. It promotes the release of other pro-inflammatory cytokines from [[macrophages]], upregulates [[Alveolar-Capillary Membrane\|collagen]] production, and enhances the expression of adhesion molecules that localize [[Functions of Blood\|leukocytes]] to sites of inflammation. 

[[Immunosuppressants|TNF-alpha inhibitors]] (also known as anti-TNF agents) are biological immunosuppressants that bind to and neutralize TNF-alpha, disrupting the inflammatory cascade and providing significant symptomatic relief in chronic autoimmune conditions.

> [!warning] Diagram Alert
> Mechanism of action of TNF-alpha inhibitors showing the binding of monoclonal antibodies and fusion proteins to soluble and membrane-bound TNF-alpha, preventing interaction with p55 and p75 cellular receptors.

---

### Mechanism of Action
*   **Target Binding:** These agents specifically bind to and neutralize both soluble and membrane-bound TNF-alpha.
*   **Receptor Blockade:** By neutralizing TNF-alpha, these drugs prevent the cytokine from interacting with its native cell surface receptors, namely the p55 receptor and p75 receptor.
*   **Downstream Effects:** This blockade reduces macrophage activation, decreases the production of [[Cytokines|interleukin-1]] and interleukin-6, and impedes leukocyte migration, effectively halting the inflammatory tissue damage.
*   **Complement Activation:** The [[monoclonal antibodies]] with an IgG1 Fc portion (like [[Infliximab]] and [[Adalimumab]]) can also activate complement-dependent cytotoxicity upon binding to membrane-bound TNF-alpha, which contributes to their high efficacy in granulomatous diseases like [[Crohn's disease]].

---

### Key TNF-$\alpha$ Inhibitors

| Drug | Type/Structure | Route of Administration | Key Clinical Features / Pharmacokinetics |
| :--- | :--- | :--- | :--- |
| **Infliximab** | Chimeric monoclonal antibody (25% mouse, 75% human) | Intravenous infusion | Half-life of 8–10 days. Requires loading doses followed by maintenance infusions every 8 weeks. High risk of forming anti-drug antibodies. |
| **Adalimumab** | Fully human monoclonal antibody (IgG1) | Subcutaneous injection | Bioavailability is ~64%, with a half-life of ~2 weeks. Given every 2 weeks. Less immunogenic than infliximab. |
| **Golimumab** | Fully human monoclonal antibody | Subcutaneous injection | Half-life of ~14 days. Administered once every 4 weeks as maintenance therapy. |
| **Certolizumab pegol** | Humanized Fab fragment bound to polyethylene glycol | Subcutaneous injection | Pegylation increases the serum half-life to ~2 weeks. Lacks an Fc region, so it does not induce complement-dependent cytotoxicity. |
| **[[Etanercept]]** | Recombinant [[fusion protein]] (human TNF-alpha receptor + Fc portion of human IgG1) | Subcutaneous injection | Acts as a "decoy receptor" to bind circulating TNF-alpha. Less effective for granulomatous conditions compared to the monoclonal antibodies. |

---

### Therapeutic Uses (Indications)
These agents are utilized for the induction and maintenance of remission in severe, refractory, or rapidly progressing inflammatory conditions, often after patients fail conventional disease-modifying antirheumatic drugs (DMARDs) like [[Methotrexate]].
*   [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] (often co-administered with Methotrexate to improve response and decrease antibody formation against the biologic)
*   Crohn's disease (specifically infliximab, adalimumab, and certolizumab; effective for fistulizing disease)
*   [[Ulcerative colitis]] (infliximab, adalimumab, golimumab)
*   [[Ankylosing spondylitis]]
*   Plaque psoriasis
*   Psoriatic arthritis
*   [[Juvenile idiopathic arthritis]]

---

### Adverse Effects & Contraindications

Because these medications suppress a fundamental pathway of the innate and adaptive immune system, they carry a significant toxicity profile:

*   **Infections (Most critical):** 
    *   Increased risk of serious [[AIDS#Opportunistic Infections|opportunistic infections]] (e.g., fungal, bacterial, viral).
    *   **Reactivation of [[Tuberculosis]] ([[National Tuberculosis Elimination Program|TB]]):** Extremely high-yield. All candidates **must** be screened for latent tuberculosis using a PPD test or Interferon-gamma release assay before initiating therapy.
    *   Increased incidence of respiratory tract infections.
*   **Malignancy:** Potential increased risk for [[lymphoma]] (e.g., [[non-Hodgkin lymphoma]]) and non-melanoma skin cancer.
*   **Cardiovascular:** Can exacerbate heart failure. **Contraindicated** in patients with moderate to severe [[Heart failure|congestive heart failure]] (CHF).
*   **Neurological:** Associated with the exacerbation or new onset of demyelinating diseases (e.g., [[multiple sclerosis]]-like syndrome). 
*   **Immunological Reactions:** 
    *   **Infusion/Injection site reactions:** Erythema, itching, swelling at the site. Infliximab infusions can cause acute fever, chills, [[urticaria]], or [[anaphylaxis]].
    *   Formation of autoantibodies (e.g., anti-nuclear antibodies) leading to drug-induced lupus.
    *   Development of neutralizing anti-drug antibodies, which can diminish clinical efficacy over time.

---

### Clinical Monitoring & Guidelines
1.  **Pre-treatment Screening:** Screen for latent tuberculosis, Hepatitis B virus, and [[Hepatitis C|Hepatitis C virus]].
2.  **Vaccinations:** Patients should be up to date on immunizations *before* starting therapy. **Avoid** concurrent administration of [[live attenuated vaccines]].
3.  **Concurrent Therapy:** Often combined with Methotrexate or [[glucocorticoids]], but this dual [[immunosuppression]] drastically raises the baseline risk of infection.

---

### Mnemonics

**"MAGIC"** – To remember the names of the TNF-$\alpha$ Inhibitors:
*   **M** – Monoclonal antibodies (most of them)
*   **A** – Adalimumab
*   **G** – Golimumab
*   **I** – Infliximab
*   **C** – Certolizumab
*(And don't forget the fusion protein: Etanercept -> "**E**tanercept acts as an **E**xtra receptor")*

**"TNF"** – To remember the absolute contraindications/risks:
*   **T** – Tuberculosis reactivation
*   **N** – Neuropathy / demyelinating diseases
*   **F** – Failing heart (severe congestive heart failure)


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
