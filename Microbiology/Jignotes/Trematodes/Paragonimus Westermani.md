---
status: pending
tags: []
subject: Microbiology
topic: Trematodes
up: 301
---
# Paragonimus Westermani

### Paragonimus westermani (The Oriental Lung Fluke)

Paragonimus westermani is a medically important Trematode (fluke) that resides in the human respiratory tract. It is the causative agent of pulmonary paragonimiasis, which classically presents as endemic hemoptysis.

#### Epidemiology and Habitat
*   **Epidemiology:** Endemic in Southeast Asian countries (Japan, Korea, Taiwan, China, Philippines), parts of Africa, and South America. In India, cases are primarily reported from Assam, Bengal, Tamil Nadu, and Kerala.
*   **Habitat:** The adult worm primarily resides encysted within the lung parenchyma of humans and other animal reservoirs (e.g., dogs, cats, pigs, and wild carnivores).

#### Morphology

**Adult Worm**
*   **Appearance:** Plump, ovoid, and reddish-brown in color, characteristically resembling a coffee bean.
*   **Size:** Measures up to 16 mm in length and 8 mm in breadth, with a broader anterior end.
*   **Tegument:** Covered entirely by spine-like scales.
*   **Suckers:** Possesses an oral sucker situated anteriorly and a ventral sucker located in the middle of the body.
*   **Internal Structures:** A large excretory bladder runs down the midline, dividing the body into two equal halves. The parasite is hermaphroditic, containing two irregularly deep-lobed testes at the posterior end.

**Eggs**
*   **Appearance:** Oval, golden-brown, and equipped with a distinct operculum (lid).
*   **Size:** Measure 80–120 µm by 45–65 µm.
*   **State:** Excreted in an unembryonated state.

**Larval Stages**
*   Passes through successive developmental stages: miracidium, sporocyst, redia, cercaria (specifically a microcercous cercaria), and finally the metacercaria (the infective form for humans).

> [!warning] Diagram Alert
> Morphological structures of Paragonimus westermani adult worm and operculated egg

---

#### Life Cycle
The life cycle of Paragonimus westermani is complex, requiring one definitive host and two intermediate hosts.

*   **Definitive Host:** Man (as well as domestic and wild carnivores like cats, dogs, and pigs).
*   **First Intermediate Host:** Freshwater snail (e.g., species of *Semisulcospira*).
*   **Second Intermediate Host:** Freshwater crab or crayfish.
*   **Infective Form:** Metacercaria residing in the flesh of crabs or crayfish.
*   **Mode of Transmission:** Ingestion of raw, undercooked, or pickled crabs/crayfish harboring metacercariae.

**Path of Migration in Humans:**
1.  **Ingestion:** Human ingests the infected crustacean.
2.  **Excystation:** The metacercariae excyst in the [[Parts of GI System|duodenum]].
3.  **Penetration:** Larvae penetrate the intestinal wall to enter the peritoneal cavity.
4.  **Migration:** They migrate through the diaphragm into the pleural cavity and finally lodge in the [[Anantomical development of lungs|lungs]].
5.  **Maturation:** Inside the lungs, they mature into adult worms, encapsulated within fibrotic cysts. 
6.  **Egg Release:** The worms lay eggs, which are either expectorated via sputum or swallowed and passed out in feces.

> [!warning] Diagram Alert
> Life cycle of Paragonimus westermani detailing migration from intestine to lungs

---

#### Pathogenesis and Clinical Features

**1. Pulmonary Paragonimiasis**
The presence of adult worms in the lungs triggers an eosinophilic granulomatous inflammation. This leads to the formation of encapsulating fibrotic capsules or cysts (usually ~1 cm in diameter), predominantly in the right lung. 
*   **Cyst Contents:** Cysts contain blood-mixed purulent fluid, eggs, and flukes. 
*   **Symptoms:** When cysts rupture into bronchioles, the patient expectorates blood-tinged, rusty sputum with a characteristic offensive, fishy odor. 
*   **Complications:** Frank [[Common Respiratory symptoms#Hemoptysis|hemoptysis]], [[chronic bronchitis]], [[bronchiectasis]], and [[lung abscess]].

**2. Extrapulmonary Paragonimiasis**
Worms can aberrantly migrate to other tissues such as the liver, spleen, abdominal wall, and brain.
*   **Cerebral Paragonimiasis:** The most severe form, presenting as space-occupying lesions in the brain parenchyma. Symptoms include fever, headache, vomiting, motor weakness, and epilepsy.
*   **Cutaneous Paragonimiasis:** Presents as migratory subcutaneous nodules.

---

#### Laboratory Diagnosis

| Diagnostic Modality | Details |
| :--- | :--- |
| **Sputum Microscopy** | Examination of early morning, deeply coughed sputum via saline mount to detect characteristic operculated eggs. Mucoid sputum may need liquefaction with sodium hydroxide. |
| **Stool Microscopy** | Frequently used in children who swallow their sputum. Uses concentration techniques (e.g., formalin-ether sedimentation) to detect eggs in feces. |
| **Serology** | Antibody detection via complement fixation test (CFT) or [[Enzyme-Linked Immunosorbent Assay\|ELISA]]. Antigen detection via Dot ELISA. Very useful in early or extrapulmonary disease when eggs are absent. |
| **Hematology** | Complete blood count reveals prominent peripheral blood eosinophilia. |
| **Imaging** | **Chest X-ray:** Shows patchy densities, cavities, or [[pleural effusion]].<br>**CT/MRI:** Modality of choice for locating extrapulmonary cysts (especially in cerebral paragonimiasis). |

---

#### Treatment and Prevention

*   **Drug of Choice:** [[Praziquantel]] (25 mg/kg, three doses per day for 2 days).
*   **Alternative Drugs:** Bithionol and niclofolan (achieve a 100% cure rate with minimal side effects).
*   **Surgical Management:** May be required for significant pulmonary cavities or cerebral space-occupying lesions.
*   **Preventive Measures:** Sanitary disposal of sputum and feces, snail control, treating infected individuals, and educating the public against eating raw or undercooked crabs and crayfish.

---

#### Mnemonic
To easily remember the key features of the disease, use the mnemonic **CRAB**:
*   **C** - **C**offee bean shaped adult worm
*   **R** - **R**usty, fishy-smelling sputum
*   **A** - **A**lternative host is a crab (Second intermediate host)
*   **B** - **B**rain cysts (Cerebral paragonimiasis is the worst complication)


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
