---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Intestine
up: 359
---

# Peutz-Jeghers Syndrome

### Definition
Peutz-Jeghers Syndrome (PJS) is an **autosomal dominant** inherited disorder characterized by the association of gastrointestinal **hamartomatous polyps** with **mucocutaneous pigmentation**.

### Aetiology and Genetics
*   **Inheritance:** Autosomal Dominant.
*   **Gene Mutation:** Mutation of the **STK11 gene** (also known as LKB1) located on **Chromosome 19**.
*   **Mechanism:** The *STK11* gene acts as a tumour suppressor. Loss of function leads to unregulated cell growth and polyp formation.

### Pathology: The Polyps
The polyps found in PJS are distinct from the adenomatous polyps seen in other syndromes (like FAP).
*   **Type:** **[[Hamartomatous Polyps - Juvenile#Hamartomatous Polyps|Hamartomatous polyps]]** (benign tumour-like malformations resulting from faulty development in an organ).
*   **Distribution:** They can occur anywhere in the GI tract but are most common in the small intestine.
    *   **Jejunum** (Most common site)
    *   Ileum
    *   Stomach
    *   Colon
    *   Rectum
*   **Histology:** They consist of a branching framework of smooth muscle fibers derived from the muscularis mucosae, covered by normal epithelium native to the site.

### Clinical Features
The syndrome is classically described by a triad: **Polyposis + Pigmentation + Family History**.

#### 1. Mucocutaneous Pigmentation
*   **Appearance:** Dark brown, black, or blue-black macules (melanin spots).
*   **Sites:**
    *   **Lips and Perioral region** (Most characteristic).
    *   **Buccal mucosa** (Inside the cheeks).
    *   Fingers, toes (digits), palms, and soles.
    *   Perianal skin.
*   **Timeline:** Usually appear in infancy or early childhood. Interestingly, the skin pigmentation often **fades at puberty**, but the buccal mucosal pigmentation tends to persist.
*   **Differentiation:** Unlike freckles, these spots do not change intensity with sun exposure.

> [!warning] Diagram Alert
> Drawing of a face showing distinctive melanin spots on the lips and around the mouth, and an open mouth showing spots on the buccal mucosa

#### 2. Gastrointestinal Symptoms
Polyps usually present in the second or third decade of life.
*   **[[Intussusception]]**: The polyps act as a lead point, causing the telescope effect of the bowel. This is often transient and recurrent, causing colicky abdominal pain.
*   **[[Upper GI bleeding|Gastrointestinal Bleeding]]**: Occult bleeding leading to Iron deficiency anaemia, or overt bleeding (Melena or Hematochezia).
*   **Intestinal Obstruction**: Caused by large polyps or intussusception.
*   **Abdominal Pain**: Recurrent colicky pain.

### Cancer Risk (Malignancy)
Although the hamartomatous polyps themselves have low malignant potential, patients with PJS have a significantly increased lifetime risk of developing cancer in the GI tract and other organs. The **Hamartoma $\rightarrow$ Adenoma $\rightarrow$ Carcinoma** sequence is observed.

| **System** | **Associated Malignancies** |
| :--- | :--- |
| **Gastrointestinal** | • [[Colorectal cancer]]<br>• [[Gastric cancer]]<br>• Small bowel cancer<br>• Pancreatic cancer (High risk) |
| **Gynaecological** | • [[Breast cancer]]<br>• [[Ovarian cancer]] (specifically Sex cord tumour with annular tubules)<br>• [[Carcinoma of Cervix\|Cervical cancer]] (Adenoma malignum) |
| **Urological** | • Testicular cancer (specifically calcifying [[Sertoli cell tumour]]) |

### Diagnosis
1.  **Clinical History:** Family history of PJS, history of intussusception or bleeding.
2.  **Physical Examination:** Inspection of lips and oral mucosa for pigmentation.
3.  **Imaging:**
    *   **Capsule endoscopy** or **MR enterography**: To visualize small bowel polyps.
    *   **Colonoscopy** and **Gastroscopy**: To assess the stomach and large bowel.
4.  **Genetic Testing:** Confirmation of *STK11* mutation.

### Management

#### Conservative/Surveillance
Surgery is not performed for the syndrome itself unless complications arise. Due to high cancer risk, strict surveillance is mandatory:
*   **GI Tract:** Regular upper and lower GI endoscopy and small bowel assessment (e.g., every 2–3 years starting late teens).
*   **Pancreas:** Screening may be considered (e.g., EUS or MRI).
*   **Breast/Gynaecology:** Regular breast screening, cervical smears, and pelvic ultrasound for women.
*   **Testes:** Testicular exam/ultrasound for men.

#### Interventional/Surgical
*   **Polypectomy**: Endoscopic removal (snare polypectomy) is preferred for accessible polyps (gastric, colonic, or accessible small bowel via Double-balloon enteroscopy) to prevent bleeding and intussusception.
*   **Surgery:** Indicated for:
    *   Acute Intussusception or Intestinal Obstruction.
    *   Severe uncontrollable haemorrhage.
    *   Malignant transformation.
*   **Surgical Strategy:** If laparotomy is required for intussusception, the bowel is reduced (if viable). Limited resection is performed only if the bowel is gangrenous or a malignancy is suspected. Intra-operative endoscopy (enteroscopy) may be used to clear other polyps ("Clean sweep") to prevent future recurrences.

### Mnemonics

**PJS** Features:
*   **P**igmented spots (Lips/Buccal mucosa)
*   **J**ejunal polyps (Hamartomas)
*   **S**TK11 gene / **S**mall bowel intussusception

**PJS** Malignancies:
*   **P**ancreas
*   **J**ejunum (GI tract)
*   **S**ex organs (Breast, Ovary, Testes, Cervix)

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
