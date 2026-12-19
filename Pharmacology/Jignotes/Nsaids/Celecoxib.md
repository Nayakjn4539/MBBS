---
status: pending
tags: []
subject: Pharmacology
topic: Nsaids
up: 174
---

# Celecoxib

**Overview**
Celecoxib is a prominent member of the Nonsteroidal anti-inflammatory drugs (NSAIDs) class, specifically designed as a highly selective [[COX - 2|Cyclooxygenase-2]] (COX-2) inhibitor. 

> [!warning] Diagram Alert
> Flowchart showing the arachidonic acid cascade, illustrating the selective blockade of the COX-2 enzyme by celecoxib while the COX-1 enzyme remains uninhibited

#### Mechanism of Action
*   **Enzyme Inhibition:** Celecoxib exerts its therapeutic effects by selectively inhibiting the COX-2 enzyme.
*   **Decreased Inflammation:** By blocking this enzyme, it prevents the conversion of [[arachidonic acid]] into pro-inflammatory [[prostaglandins]], effectively reducing inflammation and acute pain. 
*   **Gastric and Platelet Sparing:** Because it is selective, it largely spares the COX-1 enzyme, which is responsible for synthesizing prostaglandins that protect the gastric mucosa and regulate normal [[Platelets|platelet aggregation]]. 

#### Pharmacokinetics
*   **Absorption:** It is readily absorbed following oral administration. Peak plasma levels typically occur between 2 to 4 hours after dosing.
*   **Protein Binding:** The drug binds extensively to [[plasma proteins]]. 
*   **Metabolism:** Celecoxib undergoes extensive metabolism in the liver, predominantly driven by the [[cytochrome P450]] isoenzyme CYP2C9. Concurrently, it acts as an inhibitor of the CYP2D6 isoenzyme. 
*   **Excretion:** The resulting carboxylic acid metabolites and glucuronide metabolites are eliminated from the body via both feces and urine.
*   **Half-Life & Dosing:** The elimination half-life is approximately 11 hours, which makes it suitable for a convenient once or twice daily dosing regimen. 

#### Dosage Adjustments & Special Populations
*   **Geriatrics:** Elderly patients (â‰¥65 years of age) can experience up to a 2-fold higher peak concentration and area under the curve (AUC) compared to younger patients. 
*   **Hepatic Impairment:** The dosage must be reduced in patients presenting with moderate hepatic impairment. It should be strictly avoided in patients with severe hepatic disease.
*   **Renal Impairment:** It should be avoided in individuals suffering from severe renal disease. 

#### Therapeutic Indications
Celecoxib has demonstrated efficacy similar to traditional NSAIDs in pain management and is formally approved for the treatment of several inflammatory conditions:
*   [[Osteoarthritis]]
*  [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]]
*   Juvenile rheumatoid arthritis
*   [[Ankylosing spondylitis]]
*   Primary dysmenorrhea
*   Management of acute pain

#### Adverse Effects
*   **Cardiovascular Toxicity:** The most significant concern with selective COX-2 inhibitors is an increased incidence of severe cardiovascular events, including [[Myocardial Infarction)|myocardial infarction]], [[Stroke and Rheumatic Heart Disease|stroke]], and vascular death. 
*   **Gastrointestinal Effects:** While it reduces the baseline risk of gastric ulcers compared to non-selective NSAIDs, gastrointestinal side effects can still occur. 
*   **Renal Effects:** Like other NSAIDs, it can cause fluid retention, [[edema]], and worsening of [[Systemic hypertension|hypertension]]. 

#### Contraindications
*   **Post-Operative Pain:** All prescription NSAIDs, including celecoxib, share a strict black-box warning contraindicating their use for the treatment of perioperative pain in the setting of coronary artery bypass graft (CABG) surgery.

#### Drug Interactions
Vigilance is necessary when prescribing celecoxib alongside specific medications due to overlapping metabolic pathways.

| Interacting Drug Class | Mechanism / Clinical Implication |
| :--- | :--- |
| **CYP2C9 inhibitors** | May significantly decrease the metabolism of celecoxib, leading to elevated plasma concentrations and increased risk of toxicity. |
| **CYP2D6 substrates** | Because celecoxib inhibits CYP2D6, it can decrease the clearance of drugs metabolized by this pathway, heightening their systemic exposure. |

#### Mnemonic for Celecoxib
**C-E-L-E-C-O-X-I-B**
*   **C** - **COX-2** selective inhibitor
*   **E** - **Eliminated** in urine and feces
*   **L** - **Liver** metabolism via CYP2C9
*   **E** - **Eleven** hour half-life
*   **C** - **Cardiovascular risk** (increases risk of MI and stroke)
*   **O** - **Osteoarthritis** and Rheumatoid Arthritis treatment
*   **X** - **X-out** (Contraindicated) in CABG surgery
*   **I** - **Inhibits** CYP2D6
*   **B** - **Better** GI profile than non-selective NSAIDs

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
