---
status: pending
tags: []
subject: Pharmacology
topic: Drugs Acting On Skin And Mucous Membrane
up: 1351
---
# Ixekizumab

*Note: The specific information regarding Ixekizumab is not present in the provided sources. The following comprehensive medical notes are drawn from outside medical knowledge to fully address your query. You may want to independently verify this information.*

### **Ixekizumab**

**Introduction and Drug Class**
*   **Pharmacological Class**: Biologic disease-modifying antirheumatic drug (bDMARD).
*   **Drug Type**: Humanized monoclonal antibody (IgG4 subclass).
*   **Target**: Interleukin-17A (IL-17A).

> [!warning] Diagram Alert
> Flowchart illustrating the production of IL-17A by TH17 cells, its binding to the IL-17 receptor on keratinocytes driving epidermal hyperproliferation, and the specific blockade of this cytokine by the monoclonal antibody Ixekizumab

---

### **Mechanism of Action**
*   **Normal Physiology**: IL-17A is a naturally occurring cytokine produced primarily by T-helper 17 cells (Th17). It plays a crucial role in normal inflammatory and immune responses but is markedly upregulated in the pathogenesis of [[psoriasis]].
*   **Pharmacodynamics**: 
    *   Ixekizumab selectively binds with high affinity to the pro-inflammatory cytokine IL-17A.
    *   This binding neutralizes the cytokine, preventing it from interacting with the IL-17 receptor expressed on the surface of [[keratinocytes]], [[Mechanisms maintining Fluidity of Blood|endothelial cells]], and synoviocytes.
    *   *Result*: Inhibition of downstream inflammatory pathways, leading to a marked reduction in the localized inflammation, erythema, and scaling associated with plaque psoriasis.

---

### **Pharmacokinetics**
*   **Route of Administration**: Subcutaneous injection.
*   **Bioavailability**: High (ranging from 54% to 90%).
*   **Half-life ($t_{1/2}$)**: Approximately 13 days. Its long half-life allows for an intermittent maintenance dosing schedule (typically every 4 weeks after an initial loading phase).
*   **Metabolism**: Like other endogenous IgG antibodies, it is degraded into small peptides and [[amino acids]] via generalized catabolic pathways rather than by hepatic cytochrome P450 enzymes.

---

### **Clinical Indications**
1.  **Plaque Psoriasis**: For adults and pediatric patients (age 6 and older) with moderate-to-severe disease who are candidates for [[Rosacea#Systemic Therapy|systemic therapy]] or [[phototherapy]].
2.  **[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis|Psoriatic Arthritis]]**: Treatment of active psoriatic arthritis in adults.
3.  **[[Ankylosing Spondylitis]]**: Treatment of active disease.
4.  **Non-radiographic axial spondyloarthritis**: With objective signs of inflammation.

---

### **Adverse Effects**
Due to its immunosuppressive nature, altering the IL-17 pathway leads to specific adverse events:
*   **Local**: Injection site reactions (pain, erythema, swelling).
*   **Infectious**: 
    *   Increased risk of upper respiratory tract infections.
    *   Increased incidence of [[mucocutaneous candidiasis]] (IL-17 is a critical immune component for defending epithelial and mucosal surfaces against *Candida* species).
*   **Gastrointestinal**: May cause new onset or exacerbation of [[Inflammatory Bowel Disease]] (IBD), such as [[Crohn's disease]] or [[ulcerative colitis]].
*   **Hematologic**: Mild to moderate [[neutropenia]].

---

### **Contraindications & Precautions**
*   **Severe Hypersensitivity**: Contraindicated in patients with a history of severe [[anaphylaxis]] to Ixekizumab or its excipients.
*   **Active Infections**: Must not be initiated in patients with an active, clinically important infection. 
*   **[[Tuberculosis]]**: Evaluate for latent tuberculosis infection (LTBI) prior to initiating treatment. If positive, treat the LTBI before starting Ixekizumab.
*   **Immunizations**: Avoid administration of [[live attenuated vaccines]] during treatment.

---

### **Monitoring Parameters**

| Parameter | Frequency | Rationale |
| :--- | :--- | :--- |
| **Tuberculosis screening** (PPD or Interferon-gamma release assay) | Baseline | Reactivation of latent tuberculosis due to immunosuppression. |
| **Complete Blood Count** (CBC) | Baseline and periodically | To monitor for potential drug-induced neutropenia. |
| **Signs of Inflammatory Bowel Disease** | Ongoing clinical assessment | IL-17 inhibitors can unmask or exacerbate Crohn's disease or ulcerative colitis. |
| **Oral/Skin Exam** | Ongoing clinical assessment | Monitor for opportunistic fungal infections, specifically [[candidiasis]]. |

---

### **Mnemonic**
To remember the key high-yield points for exams, use the mnemonic **IXEKI**:

*   **I** - **I**nterleukin-17A (IL-17A) inhibitor
*   **X** - **X**-out plaques (Highly effective for severe plaque psoriasis)
*   **E** - **E**xacerbates IBD (Watch out for Crohn's disease)
*   **K** - **K**ills Candida defense (High risk of mucocutaneous candidiasis)
*   **I** - **I**njection site reactions (Most common adverse effect)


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
