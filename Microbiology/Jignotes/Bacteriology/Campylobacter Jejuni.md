---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 164
---

# Campylobacter Jejuni

### Morphology and General Properties
**Campylobacter jejuni** is a medically significant bacterial pathogen primarily known for causing gastrointestinal infections. 
* **Gram Staining:** Slender, spirally curved **[[Bacterial Classification#Gram-Negative Bacilli|gram-negative bacilli]]**.
* **Shape:** Highly pleomorphic; typically appears comma-shaped (resembling **Vibrio**), S-shaped, or takes on a characteristic **gull wing-shaped morphology**.
* **Size:** Measures approximately 0.5–5 µm in length and 0.2–0.5 µm in width.
* **Motility:** Actively motile due to a single polar flagellum (**monotrichous flagellum**) or **amphitrichous flagella**. This confers a distinct **darting motility**.
* **Spore formation:** Nonsporing.
* **Oxygen requirement:** Strict **microaerophilic** organism (requires 5% oxygen, 10% carbon dioxide, and 85% nitrogen for optimal growth).

> [!warning] Diagram Alert
> morphological forms of campylobacter jejuni showing single polar flagellum and gull wing shape

### Epidemiology and Transmission
* **Reservoir:** Widely distributed in nature as commensals in the **[[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]** of many wild and domestic vertebrates, most notably poultry, cattle, and sheep.
* **Transmission Route:** **Fecal-oral route**. 
* **Sources of Infection:** 
  1. Ingestion of contaminated meat (especially undercooked poultry).
  2. Consumption of contaminated water supplies or unpasteurized milk.
  3. Direct contact with infected animals.

### Pathogenesis and Virulence Factors
The exact infectious dose varies, but the pathogenesis relies on tissue invasion and toxin production:
* **Adhesins**: Facilitate bacterial attachment to the intestinal epithelium.
* **Cytotoxin**: Induces tissue destruction, leading to inflammatory colitis and dysentery.
* **[[Clostridium Perfringens#Enterotoxin|Enterotoxin]]**: Structurally and functionally related to **cholera toxin**; stimulates adenylyl cyclase activity, disrupting electrolyte and fluid balance, resulting in watery diarrhea.

### Clinical Manifestations
**Campylobacter jejuni** primarily causes acute intestinal disease but can lead to severe post-infectious sequelae.

#### 1. Intestinal Disease
* **Acute enteritis**: Typically presents after a 1 to 7-day incubation period. It is generally self-limiting, lasting days to several weeks.
* **Symptoms:** 
  * Systemic: Fever, headache, malaise, and myalgia.
  * Intestinal: Severe abdominal cramping and diarrhea (can be watery or frankly bloody).
* **Notable Presentations:** It is a leading cause of **traveler's diarrhea** and frequently mimics acute appendicitis, a condition known as **pseudoappendicitis**.

#### 2. Extraintestinal Disease & Complications
* **Bacteremia**: Often transient; primarily seen in infants, the elderly, or immunocompromised individuals.
* **Post-infectious Sequelae:**
  * **[[Guillain-Barré Syndrome - Acute Inflammatory Demyelinating Polyneuropathy|Guillain-Barré syndrome]]**: An acute demyelinating neuropathy associated predominantly with *C. jejuni* serotype O 19. Molecular mimicry occurs between the bacterial lipooligosaccharide and human peripheral nerve gangliosides.
  * **[[Reactive arthritis]]**: An autoimmune joint inflammation following the enteric infection.
  * **[[Septic abortion]]**: Rarely associated with systemic spread in pregnant patients.

### Laboratory Diagnosis

#### Microscopy
* **Gram stain**: Direct staining of feces reveals numerous polymorphonuclear leukocytes and comma, S-shaped, or gull-wing shaped **gram-negative bacilli**.
* **Wet mount preparation / Dark ground microscopy**: Demonstrates the rapid, characteristic **darting motility** of the bacilli.

#### Culture
*C. jejuni* is fastidious and requires specialized selective media and specific environmental conditions to suppress normal fecal flora.
* **Culture Media:** 
  * **Skirrow's medium**
  * **Preston selective medium**
  * **Campy-BAP medium**
* **Incubation Conditions:** Plates must be incubated under **microaerophilic conditions**. *C. jejuni* is **thermophilic**, meaning it grows best at 42°C (which also helps inhibit the growth of competing commensal bacteria).

#### Biochemical Identification
The organism can be identified and differentiated from other enteric pathogens based on its biochemical profile.

| Biochemical Test | Result |
| :--- | :--- |
| **[[Biochemical Tests for bacterial Identification#Catalase Test\|Catalase test]]** | Positive |
| **[[Biochemical Tests for bacterial Identification#Oxidase Test\|Oxidase test]]** | Positive |
| **[[Biochemical Tests for bacterial Identification#Urease Test\|Urease test]]** | Negative |
| **Nitrate reduction** | Positive |
| **Carbohydrate fermentation** | Negative (Asaccharolytic) |
| **Hippurate hydrolysis** | Positive (Differentiates *C. jejuni* from *C. coli* and *C. doylei*) |

### Treatment and Management
* **Supportive Care:** Fluid and electrolyte replacement is the primary and most crucial intervention, as the disease is typically self-limiting.
* **Pharmacological Therapy:** Antibiotics are indicated for severe, prolonged, or systemic infections.
  * *Drug of Choice:* Oral **macrolides** (e.g., **[[Erythromycin]]** or **[[Azithromycin]]**).
  * *Alternatives:* **[[Fluroquinolones|Fluoroquinolones]]** (e.g., **[[Ciprofloxacin]]** or **[[Levofloxacin]]**), although resistance is increasingly widespread.
  * *Systemic/Invasive Disease:* Parenteral **[[aminoglycosides]]**.

### Helpful Mnemonic
To easily recall the key features of *Campylobacter jejuni*, remember **CAMPY**:
* **C** - **Comma-shaped** / **Campylobacter jejuni**
* **A** - **Avian reservoir** (poultry) / **[[Arthritis]]** (reactive)
* **M** - **Microaerophilic** / **Motility** (**darting motility**)
* **P** - **Pseudoappendicitis** / **Preston selective medium**
* **Y** - **Yearns for heat** (Grows at 42°C) / Yields **Guillain-Barré syndrome**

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
