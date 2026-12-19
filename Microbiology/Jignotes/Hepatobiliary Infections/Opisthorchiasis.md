---
status: pending
tags: []
subject: Microbiology
topic: Hepatobiliary Infections
up: 540
---

# Opisthorchiasis

#### Etiology and Classification
Opisthorchiasis is a hepatobiliary infection caused by leaf-like trematodes (flukes) of the genus *Opisthorchis*. The two medically important species responsible for the disease are Opisthorchis viverrini (the Southeast Asian liver fluke) and Opisthorchis felineus (the cat liver fluke). The adult worms of both species reside primarily in the bile duct and liver of their hosts. 

#### Epidemiology
*   **Opisthorchis viverrini**: Highly endemic in Southeast Asian regions, particularly in Northern Thailand, Laos, and Cambodia.
*   **Opisthorchis felineus**: Infections are primarily localized to Central and Eastern Europe, Russia, and Kazakhstan.

#### Life Cycle and Hosts
The life cycle of these flukes is complex and requires three distinct hosts to complete its development.
*   **Definitive Host**: Man, along with feline animals (cats) and dogs.
*   **First Intermediate Host**: Freshwater snail (specifically of the Genus *Bithynia*).
*   **Second Intermediate Host**: Freshwater fishes belonging to the crab or minnow family. 

> [!warning] Diagram Alert
> flowchart showing the life cycle of Opisthorchis species, depicting the transmission from definitive host feces to snails, development into cercariae, encystment in freshwater fishes as metacercariae, and subsequent ingestion of raw fish by man or feline hosts

#### Pathogenesis and Clinical Features
The severity of the clinical manifestations is directly proportional to the worm burden.
*   **Light Infection**: Patients are usually asymptomatic.
*   **Chronic Infection and Heavy Worm Burden**: 
    *   The adult flukes cause mechanical obstruction of the bile duct and produce local irritation due to the release of toxic substances.
    *   This results in cholangitis, severe dilatation of the bile duct, and subsequent bile retention.
    *   Pathological changes include marked ductal epithelial hyperplasia, periductal inflammation, and [[fibrosis]].
    *   **Malignant Complications**: Chronic irritation over extended periods strongly predisposes individuals to the development of [[cholangiocarcinoma]] (bile duct carcinoma).
    *   Risk factors for this malignant transformation include older age (60–80 years) and pre-existing [[primary sclerosing cholangitis]].

#### Laboratory Diagnosis
*   **Microscopy**: Diagnosis heavily relies on stool microscopy to demonstrate the characteristic operculated eggs in the feces. The eggs of *O. felineus* are similar to those of *O. viverrini*, measuring roughly 30 µm × 11 µm.
*   **Antigen & Molecular Tests**: DNA hybridization and antigen detection in the stool are also utilized to accurately establish the presence of the parasite.
*   **Imaging**: Cholangiography is highly effective in detecting the anatomical site of the lesion and assessing the degree of obstruction within the biliary tract.

#### Treatment
| Infection Type | Drug of Choice | Dose and Duration |
| :--- | :--- | :--- |
| **Biliary (hepatic) flukes** (*C. sinensis, O. viverrini, O. felineus*) | [[Praziquantel]] | 25 mg/kg, three doses in 1 day |

#### Mnemonics for Opisthorchiasis
**Host Sequence:** "**S**ome **F**elines **M**eow"
*   **S**nail (1st intermediate host)
*   **F**ish (2nd intermediate host)
*   **M**an/Feline (Definitive host)

**Key Facts (OPI):**
*   **O**perculated eggs found in stool
*   **P**raziquantel is the drug of choice
*   **I**ngesting raw fish causes the infection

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
