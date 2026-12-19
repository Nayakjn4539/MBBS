---
status: pending
tags: []
subject: Microbiology
topic: Trematodes
up: 303
---

# Opisthorchis

### Classification and Habitat
* **Phylum**: Platyhelminths
* **Class**: Trematoda (Flukes)
* **Order**: Plagiorchiida
* **Superfamily**: Opisthorchioidea
* **Family**: Opisthorchiidae
* **Medically Important Species**: *Opisthorchis viverrini*, *Opisthorchis felineus*
* **Habitat**: Adult worms are hepatic trematodes that reside in the liver and bile duct of the host.

### Epidemiology
* *Opisthorchis viverrini*: Highly endemic in Southeast Asia (specifically Thailand, Laos, and Cambodia).
* *Opisthorchis felineus*: Commonly known as the cat liver fluke. Infection is limited to Central and Eastern Europe, Russia, and Kazakhstan.

### Morphology
* **Adult Worm**: Measures 7–12 mm in length. They are unsegmented, flattened, and leaf-like in appearance.
* **Eggs**: Characterized as flask-shaped operculated eggs.
* **Larval Stages**: Exhibits multiple larval stages, importantly the Pleurolophocercus cercaria (armed with spines, pigmented eye spots, and a long keeled tail) and the infective metacercariae.

> [!warning] Diagram Alert
> flow chart of the life cycle of Opisthorchis species demonstrating the progression from definitive hosts to snails to freshwater fish

### Life Cycle
Trematodes generally complete their life cycle across three different hosts.
* **Definitive Hosts**: Humans, cats, and dogs (feline animals).
* **First Intermediate Host**: Fresh water snail (e.g., Genus *Bithynia*).
* **Second Intermediate Host**: Fresh water fishes (of the crab family).
* **Mode of Transmission**: Infection is acquired by the ingestion of undercooked or raw fish harboring infective metacercariae.

> **Mnemonic:** 
> Remember the transmission sequence of the Liver Flukes with **S.F.M.** 
> **S**nails ➔ **F**ishes ➔ **M**ammals

### Pathogenesis and Clinical Features
* **Light Infection**: The majority of light infections are completely asymptomatic.
* **Chronic Infection / Heavy Worm Burden**:
  * The physical presence of adult worms causes mechanical obstruction of the bile duct.
  * Toxins released by the flukes cause severe irritation, leading to cholangitis, dilatation of the biliary tract, and bile retention.
  * Histologically, this presents as marked ductal epithelial hyperplasia, periductal inflammation, and fibrosis.
  * Adenomatous hyperplasia of the ductal epithelium may also be observed.
* **Complications**: Prolonged chronic irritation is strongly associated with the development of [[cholangiocarcinoma]] (bile duct carcinoma). Risk factors for this malignancy include elderly age (60–80 years) and pre-existing [[primary sclerosing cholangitis]].

### Laboratory Diagnosis
* **Stool Microscopy**: Diagnosis is frequently established by the detection of the characteristic flask-shaped operculated eggs in multiple stool specimens. 
  * *Note*: Because the eggs closely resemble those of *[[Clonorchis sinensis]]*, *Heterophyes*, and *Metagonimus*, definitive identification relies on the recovery of the adult worm, patient clinical history, and geographical exposure.
  * Sedimentation techniques are recommended for stool concentration.
* **Molecular Diagnostics**: DNA hybridization tests are available to detect the parasite's genetic material directly in the stool.
* **Antigen Detection**: Used to find specific parasitic antigens in stool samples.
* **Imaging Methods**: Cholangiography is utilized to detect the exact site of the lesion and any associated obstruction of the biliary tract.

### Treatment
* **Drug of Choice**: [[Praziquantel]] (administered as 25 mg/kg, three doses in 1 day).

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
