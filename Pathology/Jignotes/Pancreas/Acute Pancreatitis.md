---
status: pending
tags: []
subject: Pathology
topic: Pancreas
up: 665
Date: 2026-08-23
Time: 11:54
video link:
---
# Acute Pancreatitis

Acute pancreatitis is defined as the acute inflammation of the pancreas, usually resulting from injury to the [[exocrine pancreas]]. The fundamental pathological process involves the autodigestion of the pancreatic parenchyma by pancreatic enzymes.

### Etiology

The causes of acute inflammation of the pancreas are diverse. The most common triggers are alcoholism and [[biliary disease]] (such as gallstones), followed by idiopathic pancreatitis, which accounts for approximately 10% of cases. Other established causes include:

- **Metabolic:** [[Hyperlipoproteinemia]] and [[hypercalcemia]].
- **Genetic:** Inherited mutations in genes encoding pancreatic enzymes or their inhibitors.
- **Vascular:** [[Shock]], embolus, and [[polyarteritis nodosa]].
- **Infections:** [[Mumps]], [[coxsackie virus]], [[Mycoplasma pneumoniae]], [[Epstein-Barr virus]] (EBV), and [[cytomegalovirus]] (CMV).
- **Drugs:** Diuretics, [[azathioprine]], and mercaptopurine.
- **Miscellaneous:** Trauma, scorpion stings, and the rupture of a posterior duodenal ulcer.

> **Funny Mnemonic to Remember the Causes:**
> **"A Drunk Scorpion Met A Giant Gallstone In Vegas"**
>
> - **A**lcoholism
> - **D**rugs
> - **S**corpion stings
> - **M**etabolic (Hypercalcemia / Hyperlipoproteinemia)
> - **A**natomical (posterior duodenal ulcer rupture)
> - **G**enetic mutations
> - **G**allstones
> - **I**nfections / Idiopathic
> - **V**ascular (Shock / Embolus)

### Pathogenesis

The central mechanism driving the disease is the premature activation of [[trypsin]], which subsequently triggers a cascade that activates other pancreatic enzymes.

- The initial triggers often involve pancreatic duct obstruction, interstitial edema, defective intracellular transport, or the aberrant delivery of proenzymes to the lysosomal compartment.
- This leads to the inappropriate activation of pancreatic digestive enzymes inside the ducts and [[pancreatic acini]].
- These active enzymes are released into the interstitial spaces, peripancreatic tissues, and [[blood vessels]], culminating in massive autodigestionandacinar cell injury.

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanisms underlying the genesis of acute pancreatitis, mapping the pathway from duct obstruction and acinar cell injury down to the release of lysosomal hydrolases and ultimate autodigestion

### Morphology and Histopathology

The gross and microscopic appearance of the pancreas is characterized by profound tissue destruction and inflammation:

- **Vascular Damage:** Injury to the microvasculature leads to pronounced [[edema]].
- **Necrosis:** There is characteristic liquefactive hemorrhagic necrosis of the pancreas and fat necrosis of the peripancreatic fat.
- **Cellular Changes:** Lipases cause [[Adipocyte Differentiation|fat cells]] to lose their internal structure, becoming indistinct and ghost-like.
- **Saponification:** The entire field appears microscopically bluish due to the deposition of calcium salts, which form grossly visible chalky-white areas of fat saponification.
- **Parenchymal Destruction:** Frank destruction of pancreatic acini, ducts, and blood vessels occurs, resulting in marked hemorrhage alongside an acute inflammatory reaction.
- **Fluid Accumulation:** In severe cases, [[ascites]] develops, yielding fluid that is turbid, brownish-yellow, or blood-tinged.

_Note on the Milder Form:_ A milder, self-limiting variant exists, showing primarily interstitial edema, mild inflammation, and focal mild necrosis of acinar cells. This form is often seen in terminally ill patients, in various forms of shock, or following prolonged operations.

### Clinical Features

| Clinical Feature     | Description                                                                                                                                    |
| :------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------- |
| **Pain**             | Classic presentation is severe epigastric abdominal pain that characteristically radiates to the back.                                        |
| **Gastrointestinal** | Associated frequently with profound nausea and vomiting.                                                                                       |
| **Cutaneous Signs**  | Periumbilical hemorrhage and flank hemorrhage may appear as necrosis spreads into the [[periumbilical soft tissue]] and retroperitoneum. |

### Laboratory and Radiological Diagnosis

- **Enzyme Markers:** Elevated serum lipase and serum amylase are hallmarks of the disease, with serum lipase being the more specific marker for pancreatic damage.
- **Metabolic Panel:** [[Hypocalcemia]] frequently occurs because calcium is consumed during [[saponification]] in areas of fat necrosis. If this hypocalcemia is persistent, it serves as an indicator of a poor prognosis.
- **Imaging:** Plain [[Occupational Hazards|X-rays]] are useful to exclude the perforation of an ulcer (by checking for visible air under the diaphragm), while a [[Computed Tomographyscan|CT scan]] is critical for demonstrating an enlarged pancreas and the presence of ascites.

### Complications

| Complication                | Pathophysiological Features                                                                                                                                                                  |
| :-------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Shock**                   | Multifactorial in origin; largely driven by increased vascular permeability caused by circulating pancreatic enzymes, leading to peripancreatic hemorrhage and fluid sequestration.  |
| **Pancreatic Pseudocyst**   | Formed by fibrous tissue surrounding an area of liquefactive necrosis and pancreatic enzymes. It clinically presents as an abdominal mass with persistently elevated serum amylase. |
| **Pancreatic Abscess**      | A severe localized infection, often due to _Escherichia coli_, presenting with [[Chronic abdominal pain\|abdominal pain]], high fever, and persistently elevated serum amylase.            |
| **Systemic Syndromes**      | Can trigger life-threatening conditions like disseminated intravascular coagulation (DIC) and adult respiratory distress syndrome (ARDS).                                               |
| **Fat Necrosis (Systemic)** | Foci of subcutaneous fat necrosis may develop due to the systemic action of lipolytic enzymes that have entered the circulation.                                                        |
| **Ascites**                 | Can progress to hemorrhagic ascites.                                                                                                                                                        |
| **Chronic Disease**         | While most adequately treated patients recover, persistence of the [[inflammation]] can lead to the development of [[chronic pancreatitis]].                                                 |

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
