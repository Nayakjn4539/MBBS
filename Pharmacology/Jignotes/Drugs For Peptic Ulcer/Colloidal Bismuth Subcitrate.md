---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 782
---

# Colloidal Bismuth Subcitrate

### Colloidal Bismuth Subcitrate (CBS)

Colloidal Bismuth Subcitrate (also known as bismuth chelate or tripotassium dicitratobismuthate) is a water-soluble bismuth compound that acts as a mucosal protective agent and an antimicrobial against [[Helicobacter pylori]]. It is not an antacid, but it plays a significant role in the healing of [[peptic ulcers]]. 

> [!warning] Diagram Alert
> mechanism of action of colloidal bismuth subcitrate on the gastric mucosa showing ulcer coating, mucus and bicarbonate enhancement, and direct inhibition of helicobacter pylori

#### Mechanism of Action (MOA)
Although the exact mechanism is not entirely clear, Colloidal Bismuth Subcitrate functions through multiple protective and antibacterial pathways:
*   **Physical Barrier Formation:** It is water-soluble but precipitates in acidic environments (pH < 5). It interacts with [[glycoproteins]] in necrotic mucosal tissue to precipitate mucus glycoproteins, forming a coating that physically protects the ulcer base.
*   **Cytoprotection:** It promotes mucosal defense by increasing the local production of PGE2 (prostaglandin E2), mucus, and bicarbonate.
*   **Enzyme Inhibition:** It inhibits the proteolytic activity of [[pepsin]]. 
*   **Antimicrobial Activity:** It exerts direct toxic effects on Helicobacter pylori, detaches the bacteria from the gastric mucosa, prevents further adherence, and inhibits essential bacterial proteolytic enzymes. Resistance to bismuth does not readily develop.

#### Pharmacokinetics and Administration
*   **Absorption:** Very little of the drug is absorbed systemically from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]; the vast majority passes unchanged in the faeces.
*   **Excretion:** The small fraction that is absorbed is excreted via the urine.
*   **Dosage:** The standard regimen is 120 mg (as Bi2O3) taken orally half an hour before the 3 major meals and at bedtime for a duration of 4 to 8 weeks. 
*   **Interactions:** It should not be administered concurrently with [[milk]] or antacids, as these can alter the acidic pH required for its precipitation and activation. 

#### Clinical Uses
*   **[[Peptic Ulcer Disease]]:** Highly effective in healing ulcers, with a 60% healing rate at 4 weeks and an 80–90% healing rate at 8 weeks. 
*   **H. pylori Eradication:** Used as a core component of quadruple therapy (alongside a proton pump inhibitor, [[metronidazole]], and tetracycline). This is particularly useful as a salvage therapy or in regions with high [[clarithromycin]] and metronidazole double resistance, or for patients with macrolide or penicillin allergies.
*   **Dyspepsia and [[Gastritis]]:** Improves symptoms of nonulcer dyspepsia and gastritis that are associated with H. pylori infection.

#### Adverse Effects & Contraindications
Despite its efficacy, routine use of Colloidal Bismuth Subcitrate is often limited by poor patient acceptability due to the following side effects:
*   **Cosmetic Side Effects:** Reacts with bacterial sulfides in the GI tract to form bismuth sulfide, causing harmless but alarming blackening of the [[tongue]], dentures, and stools. The black stools are frequently mistaken for melena (GI bleeding).
*   **Gastrointestinal and Neurological:** Can cause [[Epidemiology & control of acute diarrheal disease|diarrhea]], headache, and dizziness.
*   **Encephalopathy:** In patients with impaired [[Renal Function Tests|renal function]], decreased renal excretion can lead to raised plasma concentrations of bismuth, carrying a severe risk of encephalopathy. It is contraindicated in [[Acute renal failure|renal failure]].
*   **Inconvenience:** The required QID (four times daily) dosing schedule reduces patient compliance.

#### Quick Review Mnemonic: **BISMUTH**
*   **B** - **Barrier** formation (coats the ulcer base)
*   **I** - **Inhibits** H. pylori and pepsin
*   **S** - **Secretion** of mucus, bicarbonate, and PGE2
*   **M** - **Melena**-like black stools (due to bismuth sulfide)
*   **U** - **Used** in quadruple therapy for H. pylori
*   **T** - **Tongue** and dentures turn black
*   **H** - **Headaches** and risk of encephalopathy (if renally impaired)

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
