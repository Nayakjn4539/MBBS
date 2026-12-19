---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 963
---

# Uses of Cephalosporins

### Clinical Uses of Cephalosporins

Cephalosporins are a diverse and widely used class of beta-lactam antibiotics that exhibit broad-spectrum bactericidal activity. Their therapeutic uses are broadly categorized based on their "generations," which dictate their antimicrobial spectrum and tissue penetration capabilities.

#### 1. Surgical Prophylaxis
*   **First-generation cephalosporins**, specifically **Cefazolin** (administered via i.m. or i.v. routes), are the preferred agents for [[Prophylactic Use of Antimicrobials#Surgical Prophylaxis|surgical prophylaxis]].
*   They are highly effective for most types of surgeries, including high-risk procedures involving surgical prostheses such as **artificial heart valves** and **artificial joints**.

#### 2. Central Nervous System Infections (Meningitis)
*   Optimal therapy for pyogenic meningitis requires bactericidal activity within the [[cerebrospinal fluid]] (CSF) at concentrations several times higher than the minimum bactericidal concentration (MBC) of the infecting organism.
*   **Empirical Therapy:** Intravenous third-generation agents like **Cefotaxime** or **[[Antibacterials that Inhibit Cell Wall Synthesis|Ceftriaxone]]** are the first-line drugs for empirical therapy, generally combined with **[[Ampicillin]]** or **[[Vancomycin]]**.
*   **Targeted Therapy:** For *[[Pseudomonas aeruginosa]]* induced meningitis, the most effective regimen is the combination of **Ceftazidime** and **[[Gentamicin]]**.
*   *Note:* Oral third-generation cephalosporins achieve very low CSF levels and are consequently **not** useful in treating meningitis.

#### 3. Enteric Fever (Typhoid)
*   Intravenous **Ceftriaxone** and **Cefoperazone** are currently considered the fastest acting and most reliable treatments for [[enteric fever]].
*   They are the preferred agents for empirical therapy (especially in pediatric patients) because many strains of *Salmonella typhi* have developed resistance to [[Chloramphenicol]], Ampicillin, [[Cotrimoxazole]], and increasingly to [[Fluroquinolones|Fluoroquinolones]].

#### 4. Sexually Transmitted Diseases (STDs)
*   **Gonorrhoea:** **Ceftriaxone** is the first-choice drug for single-dose therapy of gonorrhoea (including strains caused by penicillinase-producing organisms). Due to rising resistance, a higher dose is recommended, and it is often combined with **[[Azithromycin]]**. **Cefuroxime** and **Cefotaxime** can also be utilized for this purpose.
*   **[[Chancroid]]:** A single dose of a third-generation [[cephalosporin]] is highly effective for chancroid.
*   **[[Syphilis]]:** **Ceftriaxone** is a reliable alternative agent for the treatment of syphilis.

#### 5. Septicaemias and Severe Gram-Negative Infections
*   For life-threatening septicaemias caused by gram-negative organisms, a cephalosporin is typically combined with an **aminoglycoside** to provide robust, synergistic bactericidal coverage.

#### 6. MRSA and Resistant Hospital-Acquired Infections
*   **Fifth-generation cephalosporins** have been specifically developed to tackle highly resistant pathogens.
*   **Ceftaroline fosamil:** Approved for the treatment of infections caused by **methicillin-resistant Staphylococcus aureus** ([[Staphylococcal infections|MRSA]]).
*   **[[Fifth Generation Cephalosporins#Ceftobiprole medocaril|Ceftobiprole medocaril]]:** Used as monotherapy for hospital-acquired pneumonia (HAP) and severe community-acquired pneumonia (CAP) associated with MRSA and penicillin-resistant *Streptococcus pneumoniae*.

---

### Generation-Wise Summary of Therapeutic Uses

| Generation | Key Drugs | Major Clinical Indications |
| :--- | :--- | :--- |
| **First Generation** | Cefazolin, Cephalexin | Surgical prophylaxis, mild skin and soft tissue infections. |
| **Second Generation** | Cefuroxime, Cefaclor | Respiratory tract infections, Gonorrhoea (alternative). |
| **Third Generation** | Ceftriaxone, Cefotaxime, Ceftazidime | Meningitis, [[Typhoid\|Typhoid]], Gonorrhoea, Syphilis, Septicaemias. |
| **Fourth Generation** | Cefepime, Cefpirome | Serious [[nosocomial infections]], febrile neutropenia. |
| **Fifth Generation** | Ceftaroline, Ceftobiprole | MRSA infections, Hospital-acquired pneumonia (HAP). |

> [!warning] Diagram Alert
> A timeline or layered pyramid flowchart showing the generations of cephalosporins from 1st to 5th, with their corresponding expansion of gram-negative coverage and anti-MRSA activity at the peak

---

### Mnemonic to Remember the Key Uses of Cephalosporins

**"CEPHS"**
*   **C** – **Cerebrospinal fluid** infections (e.g., Meningitis via Ceftriaxone/Cefotaxime)
*   **E** – **Enteric fever** (Typhoid via Ceftriaxone/Cefoperazone)
*   **P** – **[[Mycobacterium Tuberculosis#Prophylaxis|Prophylaxis]]** (Surgical via Cefazolin)
*   **H** – **Hospital-Acquired Pneumonia** (and highly resistant bugs like MRSA via 5th Gen)
*   **S** – **[[Sexually Transmitted Diseases]]** (Gonorrhoea, Syphilis, Chancroid)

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
