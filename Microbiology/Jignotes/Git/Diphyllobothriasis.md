---
status: pending
tags: []
subject: Microbiology
topic: Git
up: 522
---

# Diphyllobothriasis

**Diphyllobothriasis** is an intestinal parasitic infection caused by the broad fish tapeworm, *[[Diphyllobothrium latum]]*. It is uniquely known among tapeworms for its complex three-host life cycle and its specific association with [[Vitamin B12 deficiency]] in human hosts.

#### Classification
*   **Phylum:** Platyhelminths (Flatworms)
*   **Class:** Cestoidea (Tapeworms)
*   **Order:** Pseudophyllidea
*   **Family:** Diphyllobothriidae

#### Morphology of *Diphyllobothrium latum*
*Diphyllobothrium latum* is the largest tapeworm infecting humans, capable of reaching lengths of up to 15 meters and containing over 3,000 proglottids.

| Structure | Characteristics |
| :--- | :--- |
| **Scolex (Head)** | Spoon-shaped; lacks typical suckers and rostellum. Instead, it possesses two longitudinal grooves called bothria (one ventral and one dorsal) used for attachment to the small intestine. |
| **Neck** | Unsegmented region situated immediately behind the scolex; represents the growing end from which new proglottids arise. |
| **Strobila (Body)** | Composed of thousands of segments (proglottids) containing the reproductive organs. |
| **[[Hymenolepis Nana#Egg\|Egg]]** | Characteristically operculated eggs (having a lid-like structure), passed unembryonated in feces. |

#### Life Cycle and Transmission
The life cycle of *Diphyllobothrium latum* is indirect and complex, requiring three different hosts to complete its development. 

*   **Definitive host**: Man (and other fish-eating mammals like dogs and cats).
*   **First intermediate host**: Cyclops (a freshwater copepod).
*   **Second intermediate host**: Fish (freshwater fish).

**Stages of Development:**
1.  Unembryonated operculated eggs are passed in the feces of an infected man.
2.  In water, eggs embryonate and hatch to release a ciliated coracidium.
3.  The coracidium is ingested by a Cyclops (first intermediate host), where it develops into a procercoid larva.
4.  The infected Cyclops is eaten by a small fish (second intermediate host). The larva migrates to the fish's flesh and develops into a plerocercoid larva (also known as a sparganum).
5.  Larger predator fish may eat the smaller fish, acting as a paratenic host where the larva remains infective in the muscle tissue.

**Mode of Transmission:**
Humans acquire the infection by ingesting raw or undercooked fish containing the infective plerocercoid larva.

> [!warning] Diagram Alert
> flowchart of the life cycle of diphyllobothrium latum showing the progression from human definitive host to cyclops and fish intermediate hosts

#### Clinical Features and Pathogenesis
Most infections with *Diphyllobothrium latum* remain entirely asymptomatic. However, when symptoms and pathological changes occur, they present as follows:

*   **[[Megaloblastic anemia]]**: This is the hallmark clinical manifestation of severe diphyllobothriasis. The adult worm situates itself in the jejunum and actively competes with the host for [[Vitamin B12]] (cyanocobalamin) absorption.
*   **Neurological Manifestations**: Prolonged Vitamin B12 deficiency can lead to neuropathy, paresthesia, and subacute combined degeneration of the spinal cord.
*   **Gastrointestinal Symptoms**: Heavy worm burdens can cause mechanical irritation, mild abdominal pain, diarrhea, weight loss, and indigestion.

> **Mnemonic for Diphyllobothriasis:**
> **F**ish **T**apeworm **B**rings **12**
> **F**ish (source of infection)
> **T**apeworm (longest cestode)
> **B**othria (attachment grooves on scolex)
> **12** (Vitamin B12 deficiency)

#### Laboratory Diagnosis
Diagnosis heavily relies on stool microscopy and blood parameter analysis.

**1. Stool Microscopy**
*   **Specimen:** Feces.
*   **Finding:** Detection of characteristic bile-stained, operculated eggs in the stool via wet mount or concentration techniques.

**2. Hematological Findings**
Due to the consumption of host Vitamin B12, specific findings of megaloblastic anemia are noted on a complete blood count and peripheral smear:
*   **Mean corpuscular volume (MCV)**: Increased (> 95 fl).
*   **Mean corpuscular hemoglobin ([[Demography And Family Planning\|MCH]])**: Increased.
*   **Mean corpuscular hemoglobin concentration (MCHC)**: Normal (32–36 g/dL).
*   **Peripheral Smear**: Presence of macrocytes (enlarged red blood cells) and hypersegmented neutrophils.

#### Treatment 
| Medication Type | Drug and Dosage |
| :--- | :--- |
| **Primary Anthelmintic** | **[[Praziquantel]]** (5–10 mg/kg as a single dose) is the drug of choice. |
| **Alternative Anthelmintic** | **[[Niclosamide]]** (2 g as a single dose). |
| **Supportive Therapy** | Parenteral **Vitamin B12** supplementation is required if B12 deficiency or megaloblastic anemia is manifested. |

#### Prevention
Eradication and prevention of *Diphyllobothrium latum* focus on proper culinary and sanitary practices:
1.  **Proper cooking of fish**: Heating fish to at least 50°C for 10 minutes.
2.  **Deep freezing**: Storing fish at -10°C for at least 24 hours to kill the plerocercoid larva.
3.  Prevention of fecal contamination of freshwater lakes and rivers.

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
