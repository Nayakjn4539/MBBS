---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1521
---

### Lundh Meal Stimulation Test

_Note: While the provided sources detail the physiological mechanisms of pancreatic secretion and general pancreatic function tests, the specific procedural steps of the Lundh meal test for the pancreas are drawn from external medical knowledge. The sources also specifically reference the Lundh test in the context of a fractional test meal for evaluating `gastric secretion._

#### Physiological Basis of Meal Stimulation

The `Lundh meal stimulation test is an invasive physiological test designed to evaluate the function of the [[exocrine pancreas]]. It heavily relies on the **intestinal phase** of pancreatic secretion, which physiologically accounts for 40–60% of total pancreatic output.

When a meal enters the [[Parts of GI System|duodenum]], it triggers endogenous hormonal pathways:

- **Release of CCK:** [[Fatty acids]] and [[amino acids]] from the digested meal stimulate the `I cells of the upper small intestine to secrete [[Cholecystokinin (CCK)]]. CCK acts via the [[phospholipase-C pathway]] to increase cytosolic calcium, stimulating the `pancreatic acinar cells to release a juice rich in `digestive enzymes (e.g., [[trypsin]], `amylase, [[lipase]]).
- **Release of Secretin:** Acidic chyme stimulates `S cells in the duodenum to release [[Secretin]]. Secretin acts via the [[adenylate cyclase-cAMP pathway]] to stimulate [[pancreatic duct epithelial cells]] to secrete an aqueous component rich in `bicarbonate ions and water.
- **Neural Reflexes:** Meal distension also activates the vagovagal reflex, further enhancing the secretion of `pancreatic enzymes.

> [!warning] Diagram Alert
> Flowchart demonstrating the intestinal phase of pancreatic secretion, showing meal components stimulating I cells and S cells, leading to CCK and Secretin release, and their respective actions on acinar and ductal cells

#### Procedure of the Lundh Test

Because the test evaluates how the [[pancreas]] responds to normal food ingestion, it uses a standardized test meal to stimulate the aforementioned endogenous pathways.

1.  **Intubation:** A nasoduodenal tube is passed through the patient's nose, stomach, and placed directly into the `duodenum`.
2.  **Test Meal:** The patient is fed a standardized liquid meal (the **Lundh meal**), which contains a fixed composition of proteins, fats, and carbohydrates (typically 5% protein, 6% fat, 15% carbohydrate).
3.  **Aspiration:** Over a period of 2 hours post-ingestion, the `duodenal contents are continuously aspirated at regular intervals (e.g., every 30 minutes).

#### Parameters Analyzed

The collected duodenal aspirate is sent to the laboratory to evaluate the digestive capacity of the [[pancreatic juice]].

- The primary marker analyzed is the concentration and total output of **`trypsin`**.
- Other `pancreatic enzymes` such as **[[pancreatic amylase]]** and **`pancreatic lipase** may also be measured to assess overall `acinar cell function.

#### Clinical Significance

[[Pancreatic function tests]] are broadly utilized to diagnose `pancreatic deficiencies. The Lundh test specifically helps identify conditions involving `malabsorption and `indigestion:

- **[[Chronic pancreatitis]]:** Progressive destruction of the [[pancreatic acini]] leads to a marked reduction in enzyme output after meal stimulation.
- **[[Cystic fibrosis]]:** A mutation in the `CFTR gene (which normally encodes for the `chloride channel in the apical membrane of `ductal cells) impairs [[sodium]] and water transport. This results in thick, viscid [[exocrine secretions]] that obstruct the `pancreatic ducts, leading to acinar destruction and poor enzyme output during a meal stimulation test.
- **[[Pancreatic carcinoma]]:** Tumors blocking the `hepatopancreatic duct system prevent enzymes from reaching the duodenum.

#### Source Context: Lundh Test for Gastric Function

It is important to note that the term **`Lundh test`** is also historically applied to a **fractional test meal analysis** used for evaluating `gastric acid secretion. In this variation:

- A fixed-composition diet is provided to the patient.
- Gastric content is collected via a `Ryle's tube at specific intervals.
- The `acid output is measured to assess the functional capacity of the `parietal cell mass in the `stomach.

#### Fun Mnemonic

To remember the key hormones stimulated during a meal test:
**CCK** = **C**hyme **C**auses **K**inase (enzyme) release from Acini.
**Secretin** = **S**ecretes **S**odium bicarbonate **S**tream from Ducts.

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
