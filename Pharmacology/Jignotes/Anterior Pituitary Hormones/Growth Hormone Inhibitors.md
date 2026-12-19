---
status: pending
tags: []
subject: Pharmacology
topic: Anterior Pituitary Hormones
up: 228
---

# Growth Hormone Inhibitors

#### 1. Somatostatin Analogues
*   **Overview:** These are synthetic analogues of the endogenous hypothalamic peptide [[somatostatin]] (also known as growth hormone-inhibiting hormone). They have a significantly longer half-life than the endogenous hormone, making them viable for therapeutic use.
*   **Drugs:** 
    *   **Octreotide**
    *   **Lanreotide**
    *   **Pasireotide**
*   **Mechanism of Action:**
    *   They bind to specific somatostatin receptors (e.g., SST2, SST3, SST5) located in the [[pituitary gland]].
    *   This binding suppresses the release of [[growth hormone]] (GH) and [[thyroid-stimulating hormone]] (TSH).
    *   They additionally inhibit the release of other peptides and hormones, including [[insulin]], [[glucagon]], and [[gastrin]].
*   **Pharmacokinetics:**
    *   Often available in depot formulations that allow for convenient administration every 4 weeks.
*   **Clinical Uses:**
    *   **[[Acromegaly]]**: Considered the drug of choice for symptom control and reducing tumor size.
    *   **[[Neuroendocrine Neoplasms#Carcinoid Tumors|Carcinoid tumors]]**: Effectively controls severe [[Epidemiology & control of acute diarrheal disease|diarrhea]] and flushing episodes.
    *   **VIPoma** and **Glucagonoma**
    *   **Secretory diarrhea**
    *   **Bleeding esophageal varices**: Octreotide administered via intravenous infusion causes splanchnic vasoconstriction to halt bleeding.
*   **Adverse Effects:**
    *   **[[Cholelithiasis|Gallstones]]**: Asymptomatic cholesterol gallstones can occur with long-term treatment due to delayed gallbladder emptying.
    *   Gastrointestinal disturbances: Diarrhea, [[Chronic abdominal pain|abdominal pain]], flatulence, nausea, and [[Bile Salts\|steatorrhea]].
    *   Cardiovascular: [[Bradycardia]].

#### 2. Growth Hormone Receptor Antagonists
*   **Overview:** These drugs directly block the action of GH at its peripheral target tissues rather than inhibiting its secretion from the anterior pituitary.
*   **Drug:** 
    *   **Pegvisomant**
*   **Mechanism of Action:**
    *   It is a genetically engineered growth hormone analogue featuring specific amino acid substitutions.
    *   Acts as a competitive receptor antagonist by binding to the growth hormone receptor (GHR) and causing its internalization.
    *   Disrupts interaction at GH site 2, thereby preventing the conformational change required to stimulate JAK-STAT signaling and subsequent IGF-1 secretion from the liver.
*   **Clinical Uses:**
    *   Used primarily for **drug-resistant acromegaly** (patients who do not respond adequately to somatostatin analogues or surgical intervention).
*   **Adverse Effects & Monitoring Requirements:**
    *   **Hepatotoxicity**: Can cause an unexplained elevation of hepatic transaminases (requires regular monitoring of [[liver function tests]]).
    *   **Lipohypertrophy**: Can occur at subcutaneous injection sites, which may require cessation of therapy. This is believed to reflect the inhibition of direct GH actions on local adipocytes.
    *   **Enlargement of [[pituitary adenoma]]**: Due to the loss of negative feedback by circulating GH and IGF-1, the underlying GH-secreting adenoma might grow; this requires careful follow-up utilizing a pituitary MRI.

#### 3. Dopamine Receptor Agonists
*   **Overview:** Although [[Dopamine Precursor - Levodopa|dopamine]] generally stimulates GH release in normal individuals, it paradoxically suppresses GH secretion in a subset of patients with acromegaly.
*   **Drugs:** 
    *   **[[Bromocriptine]]**
    *   **Cabergoline**
*   **Mechanism of Action:**
    *   Activate D2 receptors located on the pituitary lactotropes and [[somatotropes]].
*   **Clinical Uses:**
    *   Used as an adjunctive or alternative oral treatment for acromegaly, though they are generally less efficacious than somatostatin analogues.
    *   Most highly effective for pituitary tumors that co-secrete GH and [[prolactin]].

> [!warning] Diagram Alert
> flowchart illustrating the hypothalamic-pituitary axis regulating growth hormone secretion, showing stimulation by ghrh, inhibition by somatostatin, and the specific peripheral sites of action for octreotide, dopamine agonists, and pegvisomant

### Summary Table: Comparison of Growth Hormone Inhibitors

| Drug Class | Examples | Target & Mechanism | Main Indications | Notable Adverse Effects |
| :--- | :--- | :--- | :--- | :--- |
| **Somatostatin Analogues** | Octreotide, Lanreotide, Pasireotide | Agonists at somatostatin receptors; inhibit GH release | Acromegaly, carcinoid tumors, bleeding esophageal varices | Gallstones, steatorrhea, bradycardia |
| **Growth Hormone Receptor Antagonists** | Pegvisomant | Block growth hormone receptor; prevent JAK-STAT signaling and IGF-1 secretion | Drug-resistant acromegaly | Elevated hepatic transaminases, lipohypertrophy, pituitary adenoma enlargement |
| **Dopamine Receptor Agonists** | Bromocriptine, Cabergoline | Agonists at D2 receptors; paradoxically inhibit GH in acromegaly | Mild acromegaly, co-secreting pituitary tumors | Nausea, orthostatic hypotension, psychosis |

*Mnemonic to remember drugs used for Acromegaly:*
**B**ig **P**eople **C**an **L**ook **O**ld
*   **B** = Bromocriptine
*   **P** = Pegvisomant
*   **C** = Cabergoline
*   **L** = Lanreotide
*   **O** = Octreotide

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
