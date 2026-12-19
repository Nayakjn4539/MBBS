---
status: pending
tags: []
subject: Pharmacology
topic: Tetracyclines And Chloramphenicol
up: 971
---
# Comparative features of Tetracyclines

### Classification and Generations of Tetracyclines

[[Tetracyclines]] are a class of broad-spectrum protein synthesis inhibitors that bind reversibly to the 30S ribosomal subunit, blocking the attachment of aminoacyl-tRNA to the A-site of the mRNA-ribosome complex.

**1. First Generation (Biosynthetic / Short-to-Intermediate Acting)**
*   [[Antibacterials that Cause misreading of m-RNA|Tetracycline]]
*   Chlortetracycline
*   [[Oxytetracycline]]
*   [[Demeclocycline]] 

**2. Second Generation (Semisynthetic / Long Acting)**
*   [[Doxycycline]]
*   [[Minocycline]]
*   Meclocycline
*   Methacycline
*   Lymecycline
*   Rolitetracycline

**3. Third Generation (Synthetic / Glycylcyclines)**
*   [[Tigecycline]] (derived from minocycline)

> [!warning] Diagram Alert
> Table or flowchart illustrating the ribosomal binding sites (30S and 50S) showing Tetracyclines specifically blocking the A-site to prevent tRNA binding

---

### Comparative Features of Key Tetracyclines

| Feature | Tetracycline / Oxytetracycline | Demeclocycline | Doxycycline | Minocycline | Tigecycline |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Generation** | First Generation | First Generation | Second Generation | Second Generation | Third Generation (Glycylcyclines) |
| **Source** | Natural / Biosynthetic | Natural / Biosynthetic | Semisynthetic | Semisynthetic | Synthetic |
| **Oral Bioavailability** | Moderate / Variable | Moderate | High (nearly 100%) | Highest (~100%) | Not absorbed orally (IV only) |
| **Duration of Action** | Short-acting | Intermediate-acting | Long-acting | Long-acting | Ultra long-acting |
| **Excretion** | Primarily Renal | Renal | Primarily Fecal (Biliary) | Hepatic metabolism | Biliary/Fecal |
| **Use in [[Acute renal failure\|Renal Failure]]** | Contraindicated | Contraindicated | **Safe** (Does not accumulate) | Safe | Safe |
| **Special Clinical Utility** | Broad-spectrum use (Acne, typical infections) | Syndrome of Inappropriate Antidiuretic Hormone (SIADH) | Drug of choice for atypical organisms and tick-borne diseases | [[Leprosy]] (First-line alternative) | Complicated intra-abdominal infections, Community-acquired pneumonia (CAP), Bacteremia, [[Staphylococcal infections\|MRSA]] |
| **Noteworthy Characteristics** | Standard baseline agent | Highest risk of causing photosensitivity and [[nephrogenic diabetes insipidus]] | Preferred for oral outpatient therapy due to once or twice daily dosing | High lipid solubility; penetrates CNS well | Overcomes major resistance mechanisms (efflux pumps, ribosomal protection) |
| **Major Limitations** | High resistance rates | Induces polyuria | Esophageal irritation (pill esophagitis) | Vestibular toxicity (vertigo, ataxia) | Poor blood/urinary concentration; increased mortality in severe infections compared to other agents |

---

### Specific Therapeutic Uses

**Doxycycline Indications**
*Mnemonic:* **My Pink Rec** (or **My Pink ReC**)
*   **My**coplasma ([[Atypical pneumonia]], STDs)
*   **P**lague prophylaxis ([[Yersinia pestis]])
*   **B**orrelia ([[Lyme disease]]) -> *Think "Pink" for Borrelia/Brucella*
*   **B**rucella ([[Brucellosis]])
*   **R**ickettsial diseases ([[Scrub typhus]], [[Rocky Mountain spotted fever]])
*   **C**hlamydia (Chlamydial urethritis, [[Trachoma]])
*   *Note:* It is also an alternative for [[Cholera]] and [[Syphilis]] (in penicillin-allergic patients).

**Minocycline Indications**
*   Highly effective for Leprosy (can be used as an alternative or substitute in multi-drug regimens).
*   Used in the treatment of [[Acne vulgaris]] and Meningococcal carrier state.

**Demeclocycline Indications**
*   Rarely used as an antibiotic due to side effects.
*   Acts as a V2 receptor antagonist in the kidneys, making it highly effective for the management of SIADH. 

**Tigecycline Indications**
*   Reserved for multi-drug resistant organisms, including Methicillin-resistant Staphylococcus aureus (MRSA) and Vancomycin-resistant enterococci (VRE).
*   Used for complicated skin, soft-tissue, and intra-abdominal infections. 

---

### Adverse Effects of Tetracyclines

*Mnemonic:* **Tetra PACKET**
*   **P**hotosensitivity: Maximum risk with Demeclocycline. Patients must use sunscreen.
*   **A**cute renal failure / Anti-anabolic effect: Inhibits bone growth and can worsen [[uremia]] in patients with pre-existing renal disease (except Doxycycline).
*   **C**alcium binding: Chelates with calcium. Contraindicated with antacids, milk, or iron supplements due to severely decreased absorption.
*   **K**idney V2 receptor blockade: Causes nephrogenic diabetes insipidus (specifically Demeclocycline).
*   **E**sophagitis: Pill esophagitis is common (especially with Doxycycline); patients should take it with plenty of water and remain upright.
*   **E**xpired drug toxicity: Degrades into toxic metabolites causing Fanconi syndrome (proximal renal tubular dysfunction).
*   **T**eeth: Causes permanent yellow/brown discoloration of teeth and dental hypoplasia. 

**Absolute Contraindications:**
*   Pregnancy (teratogenic, affects fetal bone and teeth)
*   Children under 8 years of age
*   Co-administration with antacids, dairy products, or iron supplements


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
