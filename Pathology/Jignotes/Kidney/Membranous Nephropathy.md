---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 685
---

# Membranous Nephropathy

### Definition
Membranous nephropathy (also known as Membranous glomerulonephritis) is an immune-mediated disease of the kidney characterized by diffuse thickening of the Glomerular basement membrane (GBM) due to the deposition of subepithelial Immune complexes. It is the most common cause of [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]] in Caucasian adults. 

### Etiology and Classification
Membranous nephropathy is classified into two major categories based on its underlying etiology: primary (idiopathic) and secondary.

**1. Primary (Idiopathic) Membranous Nephropathy**
*   Accounts for the majority of cases.
*   Characterized by an autoimmune response with antibodies directed against the Phospholipase A2 receptor (PLA2R) located on the surface of Podocytes.

**2. Secondary Membranous Nephropathy**
*   Arises secondary to a known systemic disease, infection, malignancy, or drug exposure. 

| Category | Associated Conditions / Triggers |
| :--- | :--- |
| **Autoimmune Diseases** | [[Systemic lupus erythematosus]] (SLE), [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] |
| **Infections** | [[Hepatitis B]], [[Hepatitis C]], [[Syphilis]], [[Malaria]], [[Schistosomiasis]] |
| **Malignancies** | Solid tumors (e.g., [[Lung carcinoma]], Colon cancer, Pancreatic cancer, Melanoma) |
| **Drugs and Toxins** | Penicillamine, Gold salts, Non-steroidal anti-inflammatory drugs (NSAIDs) |

> **Mnemonic for Secondary Causes of Membranous Nephropathy:** 
> Remember the acronym **SHIELD**:
> **S**olid tumors (Lung, Colon, Pancreas)
> **H**epatitis B and C
> **I**nfections (Syphilis, Malaria, Schistosomiasis)
> **E**rythematosus (Systemic Lupus Erythematosus)
> **L**acking obvious cause (Idiopathic/Primary - PLA2R defect)
> **D**rugs (Penicillamine, Gold, NSAIDs)

### Pathogenesis
The defining mechanism of Membranous nephropathy is an **in-situ immune complex disease**.
*   **Target Antigens:** Antibodies bind to endogenous antigens on the podocyte (like PLA2R in primary disease) or to planted exogenous antigens (like tumor or viral antigens in secondary disease).
*   **Local Deposition:** Immune complexes are formed locally right at the subepithelial zone of the capillary wall; circulating immune complexes are rarely detected (less than 25% of cases).
*   **Complement Activation:** The immune complexes trigger the complement cascade. Damage to the Glomerular basement membrane and podocytes is directly mediated by the Membrane attack complex (MAC, C5b-C9).
*   *Note:* Unlike many other forms of [[Glomerulonephritis]], there is little to no leukocytic (inflammatory) infiltration in the glomeruli.

### Morphological Features
The diagnosis of Membranous nephropathy relies heavily on characteristic findings across three microscopic techniques.

> [!warning] Diagram Alert
> ultrastructural appearance of a glomerular capillary showing electron-dense subepithelial immune complex deposits with basement membrane spikes forming the classic spike and dome pattern

| Microscopy Type | Characteristic Findings |
| :--- | :--- |
| **Light Microscopy (LM)** | Shows a diffuse, uniform thickening of the Glomerular basement membrane across all glomeruli without a significant increase in cellularity. |
| **Electron Microscopy (EM)** | Reveals irregular, electron-dense subepithelial deposits. The basement membrane matrix proliferates and protrudes between these deposits to form **"spikes"**, creating a classic ***"spike and dome"*** appearance. Extensive effacement of podocyte foot processes is also observed. |
| **Immunofluorescence (IF)** | Demonstrates a classic **granular** (lumpy-bumpy) pattern of deposition along the capillary loops, primarily consisting of [[IgG]] and Complement C3. |

### Clinical Features and Prognosis
*   **Presentation:** Patients typically present with the classic features of Nephrotic syndrome, including massive proteinuria (>3.5 g/day), hypoalbuminemia, generalized edema, hyperlipidemia, and lipiduria.
*   **Proteinuria Profile:** The proteinuria in Membranous nephropathy is generally non-selective, distinguishing it from Minimal Change Disease. 
*   **Prognosis:** The clinical course is variable, but it often carries a poorer prognosis compared to [[Minimal change disease]] because it generally exhibits a poor response to corticosteroid therapy and frequently progresses slowly to [[Chronic renal failure]].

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
