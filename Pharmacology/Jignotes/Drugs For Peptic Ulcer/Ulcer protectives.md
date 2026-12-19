---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 780
---
# Ulcer protectives

### Ulcer Protectives (Mucosal Protective Agents)

Ulcer protectives are a distinct class of drugs used in the management of [[peptic ulcer disease]] and [[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]] (GERD). Unlike antacids or antisecretory drugs that neutralize or inhibit gastric acid, these agents act by forming a physical barrier over the ulcerated gastric mucosa or by enhancing natural mucosal defense mechanisms.

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of mucosal protective agents forming a physical barrier over the ulcer crater against gastric acid and pepsin

#### 1. [[Sucralfate]]
Sucralfate is a basic aluminum salt of sulfated [[sucrose]]. It is the prototype ulcer protective drug.

*   **Mechanism of Action:** 
    *   In an acidic environment (pH < 4), sucralfate undergoes extensive cross-linking and polymerizes to produce a viscous, sticky gel. 
    *   This gel strongly adheres to [[Simple diffusion|epithelial cells]] and the base of ulcer craters by binding to [[glycoproteins]] in the necrotic tissue. 
    *   It acts as a physical barrier for up to 6 hours, protecting the ulcer from [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]] and [[pepsin]]. 
    *   It also stimulates local prostaglandin and bicarbonate secretion.
*   **Pharmacokinetics & Administration:**
    *   It is not absorbed systemically (acts locally).
    *   Must be taken on an empty stomach, usually 1 hour before meals.
    *   **Crucial Interaction:** Because it requires an acidic pH for activation, it should **not** be co-administered with antacids, H2-receptor antagonists, or proton-pump inhibitors (avoid within 30 minutes of a dose).
*   **Therapeutic Uses:**
    *   Treatment of [[duodenal ulcers]] and gastric ulcers.
    *   Prophylaxis of stress-related ulcers in critically ill patients.
    *   Treatment of radiation proctitis (given as an enema).
    *   Management of bile reflux gastropathy.
*   **Adverse Effects:**
    *   [[Constipation]] (most common, due to the aluminum content).
    *   Can decrease the absorption of other concurrent drugs (e.g., [[Fluroquinolones|fluoroquinolones]], [[tetracyclines]], [[phenytoin]], [[digoxin]]).

#### 2. Bismuth Compounds
These include [[bismuth subsalicylate]] and [[colloidal bismuth subcitrate]] (CBS). 

*   **Mechanism of Action:**
    *   They coat the ulcer base and interact with glycoproteins in the necrotic mucosal tissue to form a protective physical barrier.
    *   They inhibit the activity of pepsin.
    *   They promote the production of mucin and bicarbonate.
    *   They have a direct antibacterial effect against [[Helicobacter pylori]] (detaching the bacteria from the mucosa and leading to lysis). Resistance does not develop to bismuth.
*   **Therapeutic Uses:**
    *   A core component of **quadruple therapy** for H. pylori eradication (combined with a proton pump inhibitor, [[metronidazole]], and tetracycline).
    *   Treatment of acute diarrhea and traveler's diarrhea.
*   **Adverse Effects:**
    *   Harmless blackening of stools (due to the formation of bismuth sulfide in the colon).
    *   Darkening of the tongue.
    *   Prolonged use can rarely lead to bismuth toxicity (encephalopathy).

#### 3. [[Misoprostol]] 
While primarily a synthetic prostaglandin E1 analogue, misoprostol exerts potent mucosal protective effects.

*   **Mechanism of Action:**
    *   Enhances mucosal defense by stimulating the secretion of gastric mucus and bicarbonate.
    *   Improves gastric mucosal blood flow.
    *   At higher doses, it also exerts a moderate inhibitory effect on gastric acid secretion.
*   **Therapeutic Uses:**
    *   Specifically indicated for the prevention and treatment of NSAID-induced gastric ulcers. NSAIDs inhibit endogenous prostaglandins, which misoprostol effectively replaces.
*   **Adverse Effects & Contraindications:**
    *   [[Acute Diarrhoeal Diseases|Diarrhea]] and abdominal cramps are very common side effects.
    *   **Strictly contraindicated in pregnancy:** It stimulates uterine contractions and can cause abortion or premature labor.

#### 4. Miscellaneous Ulcer Protectives

| Drug | Key Features & Clinical Pearls |
| :--- | :--- |
| **Rebamipide** | Stimulates prostaglandin generation and scavenges [[reactive oxygen species]] in the gastric mucosa. Used mostly in Asian countries for ulcer therapy. |
| **Ecabet** | Increases the formation of prostaglandin E2 and prostaglandin I2. Used for ulcer therapy in Japan. |
| **Carbenoxolone** | A derivative of glycyrrhizic acid (found in licorice root). Enhances mucosal barrier but inhibits 11β-hydroxysteroid dehydrogenase. This leads to excessive mineralocorticoid receptor activation, causing [[hypokalemia]] and [[Systemic hypertension\|hypertension]]. Seldom used today. |

---
**💡 Mnemonic for Ulcer Protectives:**
Remember the main drugs with **"BMS"** (Barrier Mucosa Shield):
*   **B** - Bismuth compounds (Black stools, Bacteria-killing)
*   **M** - Misoprostol (Mucus maker, Maternity contraindicated)
*   **S** - Sucralfate (Sticky polymer, Stomach empty)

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
