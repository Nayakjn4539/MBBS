---
status: pending
tags: []
subject: Pharmacology
topic: Androgens And Related Drugs
up: 288
---

# Antiandrogens

### Classification of Antiandrogens
Antiandrogens are pharmacological agents that block the synthesis or physiological action of endogenous [[androgens]]. They are broadly classified into three major groups based on their molecular targets:
1. **Androgen Receptor Antagonists** (Non-steroidal agents)
2. **5-Î± Reductase Inhibitors**
3. **Androgen Synthesis Inhibitors**

*(Note: Gonadotropin-releasing hormone analogues are also utilized to achieve systemic androgen deprivation but work centrally via the hypothalamic-pituitary axis rather than peripherally).*

> [!warning] Diagram Alert
> Flowchart categorizing antiandrogens into receptor antagonists, 5-alpha reductase inhibitors, and synthesis inhibitors, along with their primary cellular sites of action in the androgen biosynthesis and signaling pathways

### 1. Androgen Receptor Antagonists
These drugs competitively bind to the androgen receptor (AR), preventing the binding of [[testosterone]] and [[dihydrotestosterone]] (DHT), which subsequently decreases receptor-mediated transcriptional activity.

#### First-Generation Nonsteroidal Agents
*   **Drugs:** Flutamide, Bicalutamide, and Nilutamide.
*   **Use:** Frequently prescribed in combination with [[GnRH agonists]] to prevent the initial "tumor flare" associated with medical castration in advanced prostate cancer.

#### Second-Generation Nonsteroidal Agents
These newer agents possess a much higher binding affinity for the androgen receptor and lack the partial agonist activity that limits older agents.
*   **Enzalutamide:**
    *   *Mechanism:* Exhibits a 5 to 8-fold higher binding affinity for the androgen receptor compared to bicalutamide.
    *   *Pharmacokinetics:* Administered orally once daily; it is heavily metabolized by the liver enzymes CYP2C8 and CYP3A4. It is also a strong inducer of multiple hepatic cytochrome P450 enzymes (such as CYP3A4, CYP2C9, and CYP2C19), posing a risk for numerous drug-drug interactions.
    *   *Therapeutic Uses:* Highly effective at prolonging survival in patients with nonmetastatic and metastatic castration-resistant prostate cancer.
    *   *Adverse Effects:* Commonly causes fatigue, back pain, hot flush, [[constipation]], and [[Systemic hypertension\|hypertension]]. Because it can cross the Blood-Brain Barrier, there is a small, dose-dependent risk of drug-induced [[seizures]].
*   **Apalutamide:**
    *   *Pharmacokinetics:* Administered orally once daily with near 100% bioavailability. Like enzalutamide, it acts as a strong inducer of CYP3A4 and CYP2C19.
    *   *Therapeutic Uses:* Approved for nonmetastatic castration-resistant prostate cancer and metastatic castration-sensitive prostate cancer.
    *   *Adverse Effects:* Side effects mirror those of enzalutamide, including fatigue, hypertension, rash, hot flush,[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]], and a similar slight risk of seizures (hypothesized to relate to off-target interaction with the GABAA receptor).

### 2. 5-Î± Reductase Inhibitors
*   **Drugs:** [[5-Alpha Reductase Inhibitors|Finasteride]] and Dutasteride.
*   **Mechanism of Action:** Block the 5-Î± reductase enzyme, effectively preventing the peripheral conversion of testosterone into the more biologically active and potent dihydrotestosterone (DHT).
*   **Therapeutic Uses:**
    *   [[Benign prostatic hyperplasia]] (BPH): Utilized to decrease the size of the [[prostate gland]] and improve urinary outflow symptoms over 6-12 months.
    *   [[Alopecia Areata|Alopecia]]: Employed systemically in lower doses to halt or reverse male pattern baldness.
*   **Adverse Effects:** Impotence and decreased libido are well-documented side effects.

### 3. Androgen Synthesis Inhibitors
*   **Drug:** Abiraterone.
*   **Mechanism of Action:** Selectively and irreversibly inhibits key enzymes (such as CYP17A1) required for the biosynthesis of androgens in the testes, [[Adrenal Glands - Anatomy and Physiology|adrenal glands]], and inside the prostate tumor tissue itself.

### 4. Medical Castration Agents (GnRH Analogues)
While not directly antagonizing androgens at the cellular level, these agents are critical pillars of androgen deprivation therapy (ADT).
*   **Drugs:** Leuprolide, Nafarelin, and Goserelin.
*   **Mechanism of Action:** Initial continuous administration overstimulates the [[pituitary gland]] to release [[luteinizing hormone]], causing a transient, acute increase (flare) in serum testosterone. Within 3 to 4 weeks, the receptors undergo complete desensitization, leading to a near-total blockade of luteinizing hormone secretion and suppression of gonadal androgen production.
*   **Management of Tumor Flare:** To mitigate the transient rise in testosterone (which can critically worsen bone pain or cause spinal cord compression in patients with metastatic disease), concurrent administration of an oral androgen receptor antagonist is strictly required for the first 2 to 4 weeks of therapy.

### Summary Table of Antiandrogen Pharmacology

| Drug Class | Key Agents | Primary Mechanism of Action | Major Clinical Uses |
| :--- | :--- | :--- | :--- |
| **First-Gen AR Antagonists** | Flutamide, Bicalutamide, Nilutamide | Competitive blockade of the androgen receptor | Prostate cancer (often combined with GnRH analogues) |
| **Second-Gen AR Antagonists** | Enzalutamide, Apalutamide | High-affinity competitive blockade of the androgen receptor | Castration-resistant prostate cancer |
| **5-Î± Reductase Inhibitors** | Finasteride, Dutasteride | Inhibition of conversion of testosterone to dihydrotestosterone | Benign prostatic hyperplasia, Alopecia |
| **Synthesis Inhibitors** | Abiraterone | Inhibition of androgen biosynthetic enzymes | Advanced Prostate cancer |
| **GnRH Agonists** | Leuprolide, Goserelin | Pituitary gland desensitization leading to decreased luteinizing hormone | Androgen deprivation therapy for Prostate cancer |

### Helpful Mnemonic
To easily recall the primary antiandrogens and 5-Î± reductase inhibitors, remember **"FADE B"**:
*   **F** - Flutamide / Finasteride
*   **A** - Apalutamide / Abiraterone
*   **D** - Dutasteride
*   **E** - Enzalutamide
*   **B** - Bicalutamide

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
