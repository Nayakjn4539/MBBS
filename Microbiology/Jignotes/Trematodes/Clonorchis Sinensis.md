---
status: pending
tags: []
subject: Microbiology
topic: Trematodes
up: 302
---

# Clonorchis Sinensis

### General Overview
Clonorchis sinensis, commonly known as the Chinese liver fluke or Oriental liver fluke, is a medically significant hepatic trematode (fluke). It belongs to the phylum Platyhelminths and primarily causes [[clonorchiasis]], an infection of the biliary tract. 

### Habitat
* **Adult worms**: Reside in the bile duct and liver of the definitive host.

### Morphology
Trematodes generally exist in three morphological forms: the adult worm, the egg, and the larval forms.
* **Adult Worm**: Flat, leaf-like, and unsegmented.
* **Eggs**: Small, oval, and characteristically possess an operculum (referred to as operculated eggs).
* **Larval Stages**: The parasite passes through multiple larval stages:
  1. Miracidium
  2. Sporocyst
  3. Redia
  4. Cercaria: Specifically described as Pleurolophocercus cercaria, which is armed with spines, has pigmented eye spots, and features a long keeled tail.
  5. Metacercaria: The infective form for humans, found encysted in the flesh of freshwater fish.

> [!warning] Diagram Alert
> Schematic diagram of adult worm, operculated egg, and cercaria larva of Clonorchis sinensis

### Life Cycle
The life cycle of Clonorchis sinensis is complex and requires three different hosts to complete.

| Host Type | Specific Host |
| :--- | :--- |
| **Definitive Host** | Man, and other domestic/wild animals (dogs, cats, pigs, rats, weasels). |
| **First Intermediate Host** | Freshwater snail. |
| **Second Intermediate Host**| Freshwater fish (specifically of the family Cyprinidae). |

* **Infective Form**: Metacercaria.
* **Mode of Transmission**: Humans acquire the infection by ingesting undercooked, pickled, or raw freshwater fish harboring the encysted metacercariae. 

> **Mnemonic for Hosts:** **M.S. Fish**
> * **M**an (Definitive host)
> * **S**nail (1st Intermediate)
> * **Fish** (2nd Intermediate)

> [!warning] Diagram Alert
> Life cycle flowchart of Clonorchis sinensis illustrating transmission from snail to fish to human

### Pathogenesis and Clinical Features
The clinical spectrum of clonorchiasis largely depends on the worm burden. 
* **Light Infection**: Usually asymptomatic.
* **Chronic/Heavy Infection**: 
  * The adult worms cause mechanical obstruction of the bile duct.
  * Toxins released by the flukes cause severe irritation leading to cholangitis, bile retention, and dilatation of the bile duct.
  * Histologically, there is marked ductal epithelial hyperplasia, periductal inflammation, and [[fibrosis]].
  * Adenomatous hyperplasia of the ductal epithelium may also be observed.
* **Severe Complications**:
  * **[[Cholangiocarcinoma]]**: Chronic irritation of the bile duct over long periods is a major trigger for bile duct carcinoma. 
  * **Risk factors** for developing malignancy include advanced age (60–80 years) and pre-existing [[primary sclerosing cholangitis]].

### Laboratory Diagnosis
The diagnosis of Clonorchis sinensis infection relies on identifying the parasite or visualizing the damage it has caused to the hepatobiliary system.
* **Stool Microscopy**: Definitive diagnosis is made by the demonstration of characteristic operculated eggs in the stool sample.
* **Imaging Techniques**: Cholangiography is highly useful as it detects the site of the lesion and identifies obstruction of the biliary tract.

### Treatment
* **[[Drugs for Threadworm#Drug of Choice|Drug of Choice]]**: The primary treatment is **[[Praziquantel]]**.
* **Dosage**: Administered at 25 mg/kg, given in three doses in a single day.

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
