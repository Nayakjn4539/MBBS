---
status: pending
tags: []
subject: Microbiology
topic: Hepatobiliary Infections
up: 538
---

# Fascioliasis

**Etiology and Classification**
*   **Causative Agents:** [[Fasciola hepatica]] (commonly known as the sheep liver fluke) and Fasciola gigantica.
*   **Parasite Type:** Hepatic trematodes (flukes) belonging to the Platyhelminths phylum.
*   **Primary Habitat:** Liver and bile duct of the definitive hosts.

**Epidemiology**
*   A cosmopolitan zoonotic disease with a worldwide prevalence of approximately 17 million cases.
*   Highly endemic in sheep-raising countries across South America, Europe, Africa, Australia, and the Far East.
*   In India, human fascioliasis is extremely uncommon, though a few cases are reported in North/Northeastern India, Mumbai, and Vellore. Fasciola gigantica is more prevalent in India than Fasciola hepatica.

**Morphology**
*   **Adult Worm:** Large, leaf-shaped flatworm.
*   **Eggs:**
    *   Large size (130-150 Âµm by 60-90 Âµm).
    *   Operculated eggs that are unembryonated when passed in feces.
    *   Bile-stained (yellowish-brown).
    *   *Note:* Morphologically indistinguishable from the eggs of the intestinal fluke [[Fasciolopsis buski]].
*   **Larval Stages:** Include miracidia, sporocysts, rediae, cercariae, and metacercariae.

**Life Cycle**
*   **Definitive Hosts:** Sheep (principal host), goats, cattle, and humans (accidental host).
*   **Intermediate Hosts:**
    *   *First intermediate host:* Fresh water snail.
    *   *Second intermediate host:* Aquatic plants (water plants).
*   **Infective Form for Humans:** Encysted metacercariae.
*   **Mode of Transmission:** Ingestion of raw or undercooked aquatic plants harboring encysted metacercariae.

> [!warning] Diagram Alert
> Flowchart illustrating the life cycle of Fasciola hepatica showing the definitive host sheep or humans, excretion of unembryonated eggs in feces, hatching of miracidia in water, infection of the first intermediate host fresh water snail where sporocysts, rediae, and cercariae develop, release of cercariae, encystment as metacercariae on the second intermediate host aquatic plants, and ingestion by the definitive host.

**Pathogenesis and Clinical Features**
The incubation period varies from days to a few months. The disease manifests in two distinct phases:

1. **Acute Phase (Migratory Phase):**
    *   Occurs during metacercarial migration through the liver parenchyma (1-2 weeks after infection).
    *   Characterized by fever, right-upper-quadrant pain, and [[Chronic Liver Disease|hepatomegaly]].
    *   Marked peripheral blood eosinophilia.
    *   Radiological imaging (CT scan) may show characteristic migratory tracks in the liver.
2. **Chronic Phase (Biliary Phase):**
    *   Caused by the adult worm residing in the biliary tract.
    *   Leads to mechanical obstruction of the bile duct and biliary dilatation.
    *   The liver parenchyma becomes inflamed, resulting in multiple subcapsular abscesses (a condition historically termed liver rot).
    *   Can lead to biliary cirrhosis.
    *   *Crucial Distinction:* Unlike [[Clonorchis sinensis]] or Opisthorchis species, Fasciola hepatica is **not** associated with liver malignancy or [[cholangiocarcinoma]].

**Laboratory Diagnosis**
*   **Microscopy:**
    *   Detection of operculated eggs in the stool or duodenal aspirates.
    *   Since worm burden is low in acute stages, sedimentation concentration techniques are highly recommended. Floatation methods are ineffective.
*   **Serology & Immunology:**
    *   Antibody detection is highly useful during the acute phase before eggs are shed. Tests include [[Enzyme-Linked Immunosorbent Assay|ELISA]], countercurrent immunoelectrophoresis (CIEP), and Western blot.
*   **Radiology:**
    *   [[Ultrasonography]] (USG), [[Computed Tomographyscan|Computed tomography]] (CT), and [[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic resonance imaging]] (MRI) are used to detect migratory tracks, liver lesions, and biliary obstruction.
*   **Molecular Tests:**
    *   [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) and DNA probes offer high specificity and sensitivity.
*   **Blood Findings:**
    *   [[Pulmonary Eosinophilia|Eosinophilia]] is a prominent feature, especially in the acute phase.

**Treatment**

| Infection | Drug of Choice | Dosage |
| :--- | :--- | :--- |
| Fascioliasis | Triclabendazole | 10 mg/kg, given as a single dose |

> **Mnemonic for Fasciola hepatica characteristics:**
> **FASCIOLA**
> **F**luke (Leaf-shaped)
> **A**quatic plants (Second intermediate host / source of infection)
> **S**heep (Principal definitive host) and Snails (First intermediate host)
> **C**hronic stage causes biliary obstruction
> **I**nfective form is the Metacercaria
> **O**perculated eggs in stool
> **L**iver rot (Subcapsular abscesses)
> **A**nthelmintic of choice: Triclabendazole

> **Mnemonic for Trematode Larval Stages (in order):**
> **M**any **S**nails **R**eally **C**an **M**ultiply
> **M**iracidium â†’ **S**porocyst â†’ **R**edia â†’ **C**ercaria â†’ **M**etacercaria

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
