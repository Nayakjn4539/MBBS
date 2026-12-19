---
status: pending
tags: []
subject: Microbiology
topic: Trematodes
up: 305
---

# Fasciolopsis Buski

### Overview
Fasciolopsis buski is commonly known as the giant intestinal fluke. It is the largest and most common intestinal fluke infecting humans. It was first described by Busk in 1843 in the [[Parts of GI System|duodenum]] of a sailor. 

### Habitat
*   **Primary Location:** The adult worm resides in the mucosa of the duodenum and jejunum.
*   **Primary Hosts:** Humans and pigs.

### Epidemiology
*   **Endemic Regions:** Primarily found in Southeast Asian countries (e.g., India, China, Pakistan, Bangladesh, Thailand, and Malaysia). 
*   **Prevalence in India:** Highly prevalent in states like Assam, Uttar Pradesh, Bihar, Odisha, Madhya Pradesh, and West Bengal (prevalence can reach up to 22.4%).
*   **Risk Factors:** Poverty, unhygienic sociocultural practices, open pig farms, and consumption of raw aquatic plants.

---

### Morphology

#### 1. Adult Worm
*   **Size:** Measures 2 to 7.5 cm in length and 0.8 to 2 cm in breadth (the largest intestinal trematode infecting humans).
*   **Shape and Appearance:** Fleshy and leaf-like with a broad anterior end. 
*   **Key Distinguishing Features:**
    *   Lacks a cephalic cone (unlike *Fasciola hepatica*).
    *   The oral sucker and ventral sucker are located very close to each other.
    *   The intestinal caeca do not bear lateral branches.

> [!warning] Diagram Alert
> adult worm of Fasciolopsis buski showing broad anterior end without a cephalic cone and unbranched intestinal caeca

#### 2. Egg
*   **Size:** Extremely large, measuring 130–140 µm in length and 80–85 µm in width.
*   **Characteristics:** 
    *   Operculated eggs (possess a lid-like structure).
    *   Unembryonated when passed in feces.
    *   Bile-stained eggs (yellowish-brown color).
*   **Note:** The eggs are morphologically indistinguishable from those of *Fasciola hepatica*.

---

### Life Cycle

> [!warning] Diagram Alert
> life cycle of Fasciolopsis buski depicting transmission from pigs and humans to snails then to aquatic plants and back to humans via ingestion

The life cycle requires three hosts to complete:
1.  **Definitive Hosts:** Humans and pigs.
2.  **First Intermediate Host:** Freshwater snails (e.g., Genus *Segmentina* or *Hippeutis*).
3.  **Second Intermediate Host:** Aquatic plants (e.g., water caltrop, water chestnut, and water bamboo).

**Stages of Development:**
*   **Infective Form:** Metacercariae encysted on aquatic plants.
*   **Mode of Transmission:** Infection is acquired through the ingestion of raw or undercooked aquatic plants harboring the infective metacercariae.
*   **Human Cycle:** After ingestion, the metacercariae excyst in the duodenum, attach to the [[intestinal mucosa]], and mature into adult worms in about 3 months. The lifespan of the adult worm is approximately 6 months.
*   **Environmental Cycle:** Unembryonated eggs are passed in feces. In water, they hatch into miracidia, which infect snails. Inside the snail, they multiply and develop through sporocyst and rediae stages to become free-swimming cercariae, which eventually encyst on aquatic plants as metacercariae.

---

### Pathogenesis and Clinical Features

Most light infections remain asymptomatic. However, moderate to heavy worm burdens can cause significant gastrointestinal pathology.

*   **Local Trauma:** The attachment of the large adult worms to the intestinal mucosa causes deep local inflammation, ulceration, and hemorrhage.
*   **Intestinal Symptoms:** Patients frequently present with [[Chronic abdominal pain|abdominal pain]], nausea, vomiting, and mucus diarrhea.
*   **Severe Complications:** 
    *   Heavy infections may lead to [[Intestinal Obstruction in neonate|intestinal obstruction]] due to the sheer size and volume of the flukes.
    *   Malabsorption and protein-losing enteropathy can occur, resulting in profound [[Plasma Proteins|hypoalbuminemia]], generalized [[edema]], and [[ascites]].

---

### Laboratory Diagnosis

*   **Stool Microscopy:** The primary diagnostic method is the demonstration of large, operculated eggs in the stool specimen using a saline wet mount or iodine mount.
*   **Concentration Techniques:** Sedimentation techniques (like formalin-ether sedimentation) are recommended over flotation methods when the worm burden is low, as the heavy operculated eggs do not float.
*   **Definitive Identification:** Because the eggs are identical to *Fasciola hepatica* eggs, definitive species identification is often confirmed only by recovering and examining the adult worm (e.g., after purgation or treatment).

---

### Treatment 

| **Drug Category** | **Drug Name** | **Dosage & Administration** |
| :--- | :--- | :--- |
| **Drug of Choice** | [[Praziquantel]] | 25 mg/kg body weight, given in 3 divided doses in 1 day. |
| **Alternative** | [[Niclosamide]] | Administered as an alternative therapy. |

---

### High-Yield Comparison for Exams

To avoid confusion in exams, it is highly critical to differentiate between the intestinal fluke (*Fasciolopsis buski*) and the liver fluke (*Fasciola hepatica*).

| **Feature** | **Fasciolopsis buski** | **Fasciola hepatica** |
| :--- | :--- | :--- |
| **Common Name** | Giant intestinal fluke | Sheep liver fluke |
| **Habitat** | [[Parts of GI System\|Small intestine]] (Duodenum/Jejunum) | Biliary tract and liver |
| **Size** | Larger (2 to 7.5 cm) | Smaller (~3 cm) |
| **Anterior End** | Broad, lacks a cephalic cone | Prominent cephalic cone (shoulders) |
| **Suckers** | Oral sucker and ventral sucker lie very close | Suckers are well separated |
| **Intestinal Caeca** | Unbranched | Highly branched laterally |
| **Eggs** | Indistinguishable from *F. hepatica* | Indistinguishable from *F. buski* |

---

### Mnemonic

To remember the key features and transmission of *Fasciolopsis buski*, remember: **BUSKI**
*   **B** - **B**iggest intestinal fluke (Giant)
*   **U** - **U**nbranched intestinal caeca (differentiates from *F. hepatica*)
*   **S** - **S**nails and **S**wine (Pigs) are key hosts
*   **K** - **K**illed by Praziquantel
*   **I** - **I**ngestion of aquatic plants (Water chestnut/caltrop)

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
