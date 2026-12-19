---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 777
---
# Aluminium Hydroxide

### Aluminium Hydroxide in the Management of [[Peptic Ulcer Disease]]

Aluminium hydroxide is a widely used pharmacological agent categorized under nonsystemic antacids. It plays a supportive role in the management of peptic ulcer disease and [[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]] (GERD) by neutralizing gastric acid and providing rapid symptomatic relief. 

#### Classification
*   **Pharmacological Class:** Antacids
*   **Sub-class:** Nonsystemic antacids (does not significantly absorb into the systemic circulation, preventing systemic [[metabolic alkalosis]]).

#### Mechanism of Action
Aluminium hydroxide exerts its effects locally within the gastrointestinal lumen:
1.  **Acid Neutralization:** It acts as a weak base, reacting directly with [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]] (HCl) secreted by the [[parietal cells]] of the stomach to form aluminium chloride and water. 
2.  **pH Elevation:** By neutralizing existing acid, it raises the gastric pH to around 4-5. 
3.  **Pepsin Inhibition:** At a gastric pH above 4.0, the proteolytic activity of [[pepsin]] is significantly reduced, which prevents further autodigestion of the gastric mucosa and duodenal mucosa.
4.  **Mucosal Protection:** It may also stimulate local prostaglandin synthesis, enhancing the production of protective gastric mucus and bicarbonate.

> [!warning] Diagram Alert
> flowchart showing the chemical neutralization of gastric HCl by aluminium hydroxide and subsequent elevation of gastric pH leading to pepsin inactivation

#### Clinical Indications
While it has largely been replaced by [[proton pump inhibitors]] (PPIs) and [[H2 receptor antagonists]] for the actual healing of ulcers, aluminium hydroxide remains useful for:
*   **Peptic Ulcer Disease (PUD):** Used for rapid, intercurrent relief of epigastric pain and dyspepsia. 
*   **Gastroesophageal Reflux Disease (GERD):** Provides quick symptomatic relief of heartburn. Often combined with sodium alginate to form a protective raft over gastric contents.
*   **Stress-Related Ulcers:** Occasionally used for prophylaxis in critically ill or bedridden patients.
*   **[[Hyperphosphatemia]]:** Used off-label in [[chronic kidney disease]] as a phosphate binder in the gut (though largely replaced by safer alternatives due to aluminium toxicity risks).

#### Adverse Effects
The most prominent side effect of aluminium hydroxide is its effect on gastrointestinal motility. 

*   **[[Constipation]]:** Aluminium ions relax gastrointestinal smooth muscle and delay [[gastric emptying]], leading to severe, dose-dependent constipation.
*   **[[Hypophosphatemia]]:** With prolonged use, it binds to dietary phosphate in the gut, preventing its absorption and potentially leading to [[osteomalacia]] and muscle weakness.
*   **Aluminium Toxicity:** In patients with [[Acute renal failure\|renal failure]], absorbed aluminium can accumulate, causing [[Urea Cycle|encephalopathy]] and dialysis osteodystrophy.

> **Mnemonic for Antacid Side Effects:**
> *   **AluMINIMUM** = Gives you **MINIMUM** bowel movements (**Constipation**).
> *   **MAGNUM** = **Magnesium** gives you a **MAGNUM** amount of stool (**[[Acute Diarrhoeal Diseases|Diarrhea]]**).

#### Rationale for Combination Therapy
To counteract its primary adverse effect, aluminium hydroxide is rarely prescribed alone. It is almost universally combined with [[magnesium hydroxide]].

| Antacid Component | Primary GI Side Effect | Net Result in Combination |
| :--- | :--- | :--- |
| **Aluminium Hydroxide** | Constipation | **Preserves normal bowel function** (the constipating and laxative effects cancel each other out). |
| **Magnesium Hydroxide** | Diarrhea | |

*Note: These combination formulations often include methylpolysiloxane (or simethicone), an anti-foaming agent that relieves flatulence and bloating.*

#### Drug Interactions
Aluminium hydroxide frequently alters the absorption of other concurrently administered medications. It does so by altering the gastric pH (affecting drug dissolution) or by forming insoluble complexes (chelation) in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].

| Interacting Drug Class | Mechanism of Interaction | Clinical Consequence | Management |
| :--- | :--- | :--- | :--- |
| **[[Fluroquinolones\|Fluoroquinolones]]** (e.g., [[Ciprofloxacin]]) | Chelation with aluminium ions. | Decreased antibiotic absorption and potential drug failure. | Administer antibiotics 2 hours before or 4 hours after the antacid. |
| **[[Tetracyclines]]** | Formation of insoluble chelates. | Reduced antimicrobial efficacy. | Separate dosing by at least 2 hours. |
| **Iron Supplements** | Elevated pH decreases iron solubility. | Reduced absorption of elemental iron. | Avoid concurrent administration. |
| **[[Mycophenolate Mofetil]]** | Decreased gastrointestinal absorption. | Lowered immunosuppressant levels. | Do not administer simultaneously. |

#### Dosage and Administration
*   **Formulation:** Typically available as a gel, oral suspension, or chewable tablet.
*   **Dosage:** Gel 0.6–2.4 g per dose. 
*   **Timing:** Best taken 1-3 hours after meals and at bedtime to prolong the neutralization effect against food-stimulated gastric acid secretion. 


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
