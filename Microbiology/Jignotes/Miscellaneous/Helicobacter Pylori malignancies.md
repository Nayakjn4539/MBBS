---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 635
---

# Helicobacter Pylori malignancies

### **Malignancies Associated with Helicobacter Pylori**

[[Helicobacter pylori]] is a gram-negative, curved/spiral-shaped, highly motile, and urease-positive bacillus. While it is the most common cause of [[acute gastritis]], chronic atrophic gastritis, and [[peptic ulcer disease]] (both gastric ulcers and [[duodenal ulcers]]), its chronic colonization of the gastric mucosa acts as a major risk factor for specific gastrointestinal malignancies. 

#### **1. Types of H. pylori-Associated Malignancies**

Chronic infection with Helicobacter pylori is a recognized class I carcinogen. It is predominantly associated with two major types of stomach cancers:

*   **[[Gastric Adenocarcinoma]]**: The most common malignancy associated with this infection. It arises from a progressive cascade starting from superficial gastritis to chronic atrophic gastritis, followed by intestinal metaplasia, dysplasia, and finally carcinoma.
*   **Gastric B-cell Lymphoma / MALToma**: A type of Non-Hodgkin's gastric lymphoma originating from the mucosa-associated lymphoid tissue (MALT). Eradication of the bacteria in early stages can often lead to complete regression of the tumor.

*(Note: Interestingly, colonization with Helicobacter pylori has an inverse protective relationship against the development of [[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]] (GERD), [[Barrett's esophagus]], and adenocarcinoma of esophagus.)*

> [!warning] Diagram Alert
> Flowchart showing the histologic progression from normal gastric mucosa to chronic active gastritis, atrophic gastritis, intestinal metaplasia, dysplasia, and finally gastric adenocarcinoma due to chronic H. pylori infection

#### **2. Pathogenesis of Oncogenesis**

The malignant transformation is largely driven by chronic inflammation and specific bacterial [[Bacillus Anthracis#Virulence Factors|virulence factors]] that modulate host cell metabolism and induce cellular injury.

| Virulence Factor | Mechanism in Pathogenesis & Malignancy |
| :--- | :--- |
| **Urease enzyme** | Splits urea to produce ammonia ions, neutralizing stomach acid. The ammonia directly damages the gastric epithelial cells and potentiates cytotoxins. |
| **VacA (Vacuolating cytotoxin)** | Induces the formation of large vacuoles in the cytoplasm of [[Simple diffusion\|epithelial cells]], leading to cell damage and apoptosis. |
| **CagA (Cytotoxin-associated Gene A)** | Encodes a type IV secretion system (a syringe-like structure) that translocates effector molecules directly into the host cell. This alters intracellular signaling, promotes cell proliferation, and inhibits [[apoptosis]], heavily contributing to oncogenesis. |

#### **3. Clinical Features of H. Pylori Malignancies**

In early stages, the infection may present as simple [[gastritis]] or peptic ulcer disease. As malignancy develops, symptoms become more severe and alarming:
*   Epigastric pain with a burning sensation (worse on an empty stomach for gastric ulcers).
*   Unexplained weight loss and anorexia.
*   Nausea, early satiety, and vomiting.
*   Signs of upper GI bleeding: [[Hematemesis]] (coffee-ground vomiting) or melena (black, tarry stools).
*   [[Iron deficiency anemia]] secondary to chronic occult blood loss.

#### **4. Laboratory Diagnosis**

Accurate detection of Helicobacter pylori is critical to prevent progression to malignancy and to manage existing early-stage tumors (like MALToma).

**A. Non-Invasive Tests**
*   **Urea breath test**: Patient ingests radioactively labeled urea. If the bacteria are present, urease splits it into [[ammonia]] and radiolabeled CO2, which is exhaled and measured. Highly sensitive and specific; excellent for confirming eradication.
*   **[[Enzyme-linked immunosorbent assay]] (ELISA)**: Detects serum IgG antibodies to the bacteria. Cannot differentiate between active and past infections.
*   **Stool antigen test**: Detects active shedding of bacterial antigens in feces.

**B. Invasive Tests (via [[Pharyngeal Pouch and Zenker's Diverticulum#Endoscopy|Endoscopy]])**
*   **Biopsy urease test (Rapid Urease Test)**: A mucosal biopsy is placed in a urea-containing medium. A rapid color change indicates the presence of urease.
*   **Histopathology**: Endoscopy-guided multiple biopsies from the gastric antrum and corpus. Stained with Warthin-Starry silver stain or Giemsa stain to visualize the seagull-shaped curved bacilli. 
*   **Culture**: Grown on Skirrow's media or chocolate agar under microaerophilic conditions (5-10% CO2, 85% N2) at 37°C. Difficult and usually reserved for cases needing antimicrobial susceptibility testing.

#### **5. Treatment and Eradication Strategies**

Eradication of the pathogen halts the inflammatory cascade, significantly reducing the risk of gastric adenocarcinoma and often curing early-stage gastric MALToma. 

**First-Line Triple Therapy (7-14 Days)**
*Mnemonic to remember first-line therapy: **"O-C-A"** or **"O-C-M"***
*   **O**meprazole (Proton pump inhibitor)
*   **C**larithromycin (Macrolide antibiotic)
*   **A**moxicillin (or **M**etronidazole if penicillin-allergic)

**Second-Line Quadruple Therapy (14 Days)**
Used if the first-line regimen fails (confirmed by a positive Urea breath test after 1 month).
*Mnemonic: **"O-B-M-T"***
*   **O**meprazole
*   **B**ismuth subsalicylate
*   **M**etronidazole
*   **T**etracycline

If second-line therapy fails, culture of an endoscopy-guided biopsy is mandatory to guide treatment based on the antimicrobial susceptibility test.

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
