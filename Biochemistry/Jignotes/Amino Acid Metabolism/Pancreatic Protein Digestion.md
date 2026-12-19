---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acid Metabolism
up: 471
---

# Pancreatic Protein Digestion

Pancreatic protein digestion represents the major phase of protein breakdown in the gastrointestinal tract. Following partial digestion in the stomach by [[pepsin]], the acidic chyme containing oligopeptides and large polypeptides enters the small intestine, triggering the release of alkaline and enzyme-rich [[pancreatic juice]].

#### Hormonal Regulation of Pancreatic Secretion
The exocrine pancreas releases its contents under the strict control of intestinal hormones:
*   **[[Cholecystokinin#Cholecystokinin|Cholecystokinin]] (CCK):** Released by the intestinal mucosa in response to the presence of amino acids and lipids. It stimulates the pancreatic acinar cells to release zymogens (inactive enzyme precursors).
*   **[[Secretin]]:** Stimulates the pancreas to release a watery solution rich in **bicarbonate**. This neutralizes the highly acidic gastric chyme, raising the intestinal pH to ~8.0, which is the optimal pH for the activity of pancreatic proteases.

#### The Zymogen Activation Cascade
To prevent autodigestion of the [[pancreas]], proteolytic enzymes are synthesized and secreted as inactive zymogens. They are activated only upon reaching the [[Parts of GI System|duodenum]]. 

1.  **Master Activation Step:** Enteropeptidase (also known as [[Digestion of Proteins|enterokinase]]), an enzyme synthesized by and present on the luminal surface of intestinal mucosal cells, cleaves a hexapeptide from the N-terminal end of trypsinogen to form the active enzyme **[[trypsin]]**. 
2.  **Autocatalysis and Cascade:** Once formed, trypsin acts as the master activator. It autocatalytically activates more trypsinogen and is also responsible for activating all the other pancreatic zymogens.

> [!warning] Diagram Alert
> Flowchart demonstrating Enteropeptidase activating Trypsinogen into Trypsin, followed by Trypsin activating Chymotrypsinogen, Proelastase, and Procarboxypeptidases into their active forms

#### Classification and Specificity of Pancreatic Proteases
Pancreatic proteases belong to two broad functional categories:
*   **Endopeptidases:** Cleave internal peptide bonds within the polypeptide chain, breaking large molecules into smaller fragments. 
*   **Exopeptidases:** Cleave amino acids one at a time from the ends of the polypeptide chain.

*Mnemonic to remember Endopeptidase specificity:*
*   ***Tryp* on Basic stuff:** Trypsin cuts after basic amino acids.
*   ***Chymo* loves Aromatics:** Chymotrypsin cuts after bulky aromatic amino acids.
*   ***Elastase* stretches Small:** Elastase cuts after small, uncharged amino acids.

| Active Enzyme | Zymogen Form | Protease Type | Substrate Specificity (Cleavage Site) |
| :--- | :--- | :--- | :--- |
| **Trypsin** | Trypsinogen | Endopeptidase | Carbonyl side of basic amino acids: [[Arginine]], [[Lysine]] |
| **Chymotrypsin** | Chymotrypsinogen | Endopeptidase | Carbonyl side of bulky/aromatic amino acids: [[Phenylalanine]], [[Tyrosine]], [[Tryptophan]], [[Methionine]], [[Leucine]] |
| **Elastase** | Proelastase | Endopeptidase | Carbonyl side of small, uncharged amino acids: [[Alanine]], [[Glycine]], [[Serine]] |
| **Carboxypeptidase A** | Procarboxypeptidase A | Exopeptidase | C-terminal aromatic or branched hydrophobic amino acids |
| **Carboxypeptidase B** | Procarboxypeptidase B | Exopeptidase | C-terminal basic amino acids: Arginine, Lysine |

*Note: Trypsin, Chymotrypsin, and Elastase are all **[[Serine Proteases]]** (their active catalytic center contains an essential serine residue).*

#### Protective Mechanisms Against Autodigestion
*   Enzymes are safely packaged in zymogen granules within the pancreatic acinar cells.
*   The pancreas secretes **Pancreatic Secretory Trypsin Inhibitor (SPINK1)**, which binds to and inactivates any accidentally activated trypsin within the pancreas.

#### Clinical Correlates
*   **[[Acute Pancreatitis]]:** A life-threatening inflammatory condition caused by the premature, intrapancreatic activation of trypsinogen. The active trypsin then activates other proteases and lipases, leading to the autodigestion of pancreatic tissue. Diagnostic markers include elevated serum amylase and [[lipase]].
*   **Pancreatic Insufficiency:** Seen in conditions like [[Cystic Fibrosis]], [[Chronic Pancreatitis]] (often secondary to alcoholism), or surgical removal of the pancreas. The lack of pancreatic enzymes leads to incomplete digestion of proteins and fats, presenting clinically as **[[Bile Salts|steatorrhea]]** (bulky, foul-smelling, fatty stools) and undigested protein in the feces, resulting in malnutrition and wasting.
*   **[[Celiac Disease]] (Celiac Sprue):** While not a direct pancreatic defect, it is an immune-mediated enteropathy triggered by the ingestion of gluten (or gliadin). This causes destruction of the intestinal villi, vastly decreasing the surface area for absorption of the amino acids and oligopeptides produced by pancreatic digestion.
*   **Protein-Losing Enteropathy:** Excessive loss of proteins through the gastrointestinal tract, which can occur due to mucosal damage or defective absorption processes.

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
