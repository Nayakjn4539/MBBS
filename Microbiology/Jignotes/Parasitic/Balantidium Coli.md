---
status: pending
tags: []
subject: Microbiology
topic: Parasitic
up: 288
---

# Balantidium Coli

### **Taxonomy and Epidemiology**
* **Balantidium coli** is the largest protozoan and the *only* ciliated parasite infecting humans.
* **Taxonomic Classification:** It belongs to the Phylum Ciliophora, Class Litostomatea, Order Vestibuliferida, and Family Balantidiidae.
* **Habitat:** It resides in the large intestine of man, pig (which serves as the main reservoir), and other animals. 

### **Morphology**
The parasite exists in two distinct morphological stages:
* **Trophozoite**
  * It is oval-shaped and exceptionally large.
  * Covered entirely with cilia, which act as the locomotory organ and produce active motility.
  * Characteristically bears two nuclei: a large, prominent, kidney-shaped **macronucleus** and a small **micronucleus**.
* **Cyst**
  * The infective form of the parasite.
  * Non-motile, but also contains the highly visible, prominent macronucleus.

> [!warning] Diagram Alert
> Trophozoite and Cyst forms of Balantidium coli showing surface cilia and the distinct kidney-shaped macronucleus

### **Pathogenesis and Clinical Features**
* **Disease:** Causes **Balantidiasis**.
* **Transmission:** Occurs via the feco-oral route through the ingestion of food or water contaminated with infective cysts.
* **Clinical Presentation:** Often presents as dysentery by infecting the mucosa of the large intestine. 
* **Characteristic Lesion:** It produces a **flask-shaped ulcer** in the colon, which is morphologically similar to the ulcer formed by *[[Entamoeba histolytica]]*.
* **Invasiveness:** Unlike some other protozoans, it is generally not invasive beyond the intestinal tract.

### **Laboratory Diagnosis**
Diagnosis relies on the demonstration of the parasite's morphological forms in a stool specimen or feces.
* **Wet mount preparation:** 
  * A saline wet mount is highly useful for demonstrating the motile trophozoites and their cilia.
  * An iodine mount can be used to visualize the cysts.
* **Permanent Staining:**
  * Mayer's hematoxylin stain or Iron hematoxylin stain can be utilized to distinctly demonstrate the prominent macronucleus in both the trophozoite and cyst forms.

| Parasite Feature | Description |
| :--- | :--- |
| **Locomotory Organ** | Cilia |
| **Morphological Shape** | Oval |
| **Nuclei** | Macronucleus (Kidney-shaped) and Micronucleus |
| **Clinical Condition** | Balantidiasis (Dysentery) |
| **Intestinal Lesion** | Flask-shaped ulcer |

### **Treatment**
* **Drug of Choice (DOC):** **[[Antibacterials that Cause misreading of m-RNA|Tetracycline]]** (administered as 500 mg four times a day for 10 days).
* **Alternative Drug:** **[[Metronidazole]]** (administered as 750 mg three times a day for 5–7 days).
* **Prognosis:** It responds well to antimicrobial therapy. No relapse or drug resistance has been reported so far.
* **Carrier Management:** Treatment of asymptomatic carriers is strictly recommended to prevent the spread of the disease to others.

**Mnemonic to remember *Balantidium coli* features:**
**B. COLI**
* **B**iggest protozoan
* **C**ilia for locomotion
* **O**val shape
* **L**arge intestine habitat / **L**esion is a flask-shaped ulcer
* **I**nfects pigs (main reservoir)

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
