---
status: pending
tags: []
subject: Pharmacology
topic: Nsaids
up: 162
---

# Non-selective COX inhibitors

### Mechanism of Action
Nonsteroidal anti-inflammatory drugs (NSAIDs) are a class of non-narcotic, non-opioid [[Teratology and prescribing in pregnancy#Analgesics|analgesics]] characterized by their anti-inflammatory, antipyretic, and uricosuric properties without carrying an addiction liability. 

*   **Enzyme Inhibition:** NSAIDs act primarily by inhibiting the cyclooxygenase enzymes ([[Cyclooxygenase Inhibitors|COX]]), which catalyze the first step in prostanoid biosynthesis. This inhibition prevents the conversion of [[arachidonic acid]] to [[prostaglandins]] and [[thromboxanes]].
*   **Reversibility:** With the notable exception of [[aspirin]], which is an irreversible inhibitor, other non-selective NSAIDs bind to the cyclooxygenase enzymes reversibly and compete directly with arachidonic acid at the active site.
*   **Non-selectivity:** Non-selective NSAIDs inhibit both COX-1 and COX-2. 
    *   *COX-2 inhibition:* Responsible for the therapeutic anti-inflammatory and analgesic actions.
    *   *COX-1 inhibition:* Responsible for the prevention of cardiovascular events via platelet inhibition, but also accounts for most adverse effects, particularly in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and kidneys.

> [!warning] Diagram Alert
> Flowchart showing the arachidonic acid pathway, highlighting the conversion of arachidonic acid to prostaglandins via COX-1 and COX-2 enzymes, and the exact site of inhibition by non-selective NSAIDs

### Chemical Classification
Non-selective NSAIDs are chemically dissimilar agents categorized based on their acidic derivations.

| Chemical Class | Representative Drugs |
| :--- | :--- |
| **Derivatives of salicylic acid** | Aspirin, Diflunisal, Salsalate |
| **Derivatives of propionic acid** | [[Ibuprofen]], Fenoprofen, Flurbiprofen, Ketoprofen, Naproxen, Oxaprozin |
| **Derivatives of acetic acid** | [[Diclofenac]], Etodolac, [[Indomethacin]], Ketorolac, Nabumetone, Sulindac, Tolmetin |
| **Derivatives of enolic acid (Oxicams)** | Meloxicam, [[Piroxicam]] |
| **Fenamates** | Mefenamic acid, Meclofenamate |

### Clinical Indications
Beyond the generalized treatment of mild-to-moderate arthritic pain (nociceptive pain), non-selective NSAIDs have specific therapeutic applications:

*   **Systemic Mastocytosis:** Prostaglandin D2 released from mast cells causes severe flushing and [[Postural Hypotension|hypotension]]; the addition of aspirin or ketoprofen can be beneficial in blocking this pathway.
*   **[[Vitamin B3|Niacin]] Tolerability:** Aspirin can inhibit the intense facial flushing mediated by PGD2 release in the skin when large doses of niacin are administered for [[hyperlipidemia]].
*   **Familial Colonic Polyposis:** Prostaglandins are implicated in the growth of colonic polyps and colon cancer; NSAIDs afford relief by reducing polyp formation.

### Adverse Effects
The adverse effect profile of non-selective NSAIDs is predominantly linked to the loss of homeostatic prostaglandins synthesized by COX-1.

**Mnemonic to remember NSAID adverse effects:** **BARFS**
*   **B**leeding / Blood loss
*   **A**sthma precipitation
*   **R**enal toxicity
*   **F**etal effects (closure of ductus arteriosus)
*   **S**tomach ulcers

1.  **Gastrointestinal Toxicity:** 
    *   Presents as gastric pain, mucosal erosion, peptic ulceration, and [[Upper GI bleeding|gastrointestinal bleeding]].
    *   Pathophysiology: Inhibition of COX-1 blocks the synthesis of gastroprotective PGE2 and PGI2. This reduction decreases mucus secretion and bicarbonate secretion, while enhancing gastric acid secretion and promoting mucosal ischaemia.
2.  **Renal Toxicity:** 
    *   Prolonged use at higher doses can lead to analgesic nephropathy and reversible azotemia.
    *   Prostaglandins normally promote renal vasodilation and oppose [[antidiuretic hormone]] to maintain perfusion during hypovolaemia; inhibiting this causes salt retention and water retention, leading to [[edema]].
3.  **Cardiovascular Risk:** 
    *   Increased risk of [[Myocardial Infarction)|myocardial infarction]] and [[Stroke and Rheumatic Heart Disease|stroke]] is noted, caused by the suppression of cardioprotective COX-2 derived PGI2. 
    *   While naproxen might be an exception for some individuals due to long half-life platelet inhibition, the FDA requires a cardiovascular risk warning for all prescription NSAIDs.
4.  **Respiratory Effects:** 
    *   Can precipitate aspirin-sensitive asthma by shunting arachidonic acid metabolism toward leukotriene synthesis.
    *   Can also cause the degranulation of mast cells.
5.  **Obstetric Complications:** 
    *   Delay or prolongation of labor and premature closure of the ductus arteriosus.

### Contraindications & Drug Interactions
*   **Contraindicated Comorbidities:** Use must be heavily monitored or avoided in patients with a history of [[peptic ulcer disease]], [[Systemic hypertension\|hypertension]], [[Heart failure|congestive heart failure]], renal insufficiency, and hemostatic disorders.
*   **Drug Interactions:** NSAIDs interfere with the therapeutic antihypertensive effect of [[Classification and mechanism of action of diuretics|diuretics]].

### Specific Drug Profile: Piroxicam
*   **Pharmacodynamics:** A long-acting, potent, non-selective, reversible COX inhibitor with an anti-inflammatory potency similar to indomethacin.
*   **Unique Actions:** Lowers prostaglandin concentration in synovial fluid, inhibits [[Platelets|platelet aggregation]] (prolonging bleeding time), decreases production of free radicals and IgM rheumatoid factor, and inhibits leucocyte chemotaxis.
*   **Pharmacokinetics:** Rapidly and completely absorbed, 99% bound to [[plasma proteins]], metabolized in the liver, undergoes enterohepatic cycling, and features a long plasma half-life of nearly 2 days (allowing for single daily administration).
*   **Clinical Use:** Highly suitable as a long-term anti-inflammatory drug in[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]], [[osteoarthritis]], and [[ankylosing spondylitis]]. (Dose: 20 mg twice daily for two days, followed by a maintenance dose of 20 mg once daily).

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
