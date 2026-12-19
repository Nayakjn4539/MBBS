---
status: pending
tags: []
subject: Pathology
topic: Salivary Glands
up: 558
---

# Sialadenitis

`Sialadenitis is the inflammation of the `salivary glands`. The condition can be broadly classified into acute and chronic forms, with the chronic form being significantly more common in clinical practice.

### Etiology and Classification

The causative factors of `sialadenitis` are diverse and are categorized into infective, autoimmune, and obstructive/non-obstructive etiologies.

**1. Viral Infections**

- **Mumps:** This is the most common inflammatory lesion affecting the salivary glands, particularly the `parotid glands. It primarily targets school-age children and is characterized by a classic pathological triad: `epidemic parotitis (mumps), orchitis-oophoritis, and [[Acute Pancreatitis|pancreatitis]].
- **Cytomegalovirus (CMV):** A less common viral cause that occurs in the `parotid glands` of infants and young children.

**2. Bacterial and Mycotic Infections**

- **Acute Bacterial Sialadenitis:** Bacterial infections more often cause the acute form of the disease. The most common precipitating factor is an obstructing stone ([[sialolithiasis]]), which leads to a secondary [[Staphylococcus aureus]] infection. It is typically a unilateral process.
- Other predisposing factors for acute bacterial infection include acute infectious fevers, general debility, old age, and `dehydration.
- **Acute Postoperative Parotitis:** Results from the ascent of microorganisms up the [[parotid duct]] from the [[oral cavity]] following surgical procedures.
- **Specific Granulomatous Infections:** Chronic inflammatory diseases such as [[tuberculosis]], [[actinomycosis]], and other mycoses may rarely involve the salivary glands.

**3. Autoimmune Diseases**

- **Sjögren's Syndrome:** An autoimmune disorder characterized by the triad of dry eyes (`keratoconjunctivitis sicca), dry mouth ([[xerostomia]]), and [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]].
- **Mikulicz's Syndrome:** A combination of inflammatory enlargement of both the salivary glands and `lacrimal glands associated with `xerostomia`.

**4. Chronic Sialadenitis**

- **Recurrent Obstructive Type:** Repeated attacks of acute inflammation due to ascending infection caused by `calculi, strictures, surgery, or injury ultimately lead to chronicity.
- **Recurrent Non-obstructive Type:** Recurrent mild ascending infections occur due to conditions that reduce [[salivary secretion]]. Causes include drugs causing hyposalivation (e.g., `antihistamines, [[antihypertensives]], `antidepressants), irradiation, and congenital malformations of the `duct system.

**_Mnemonic to remember the causes of Sialadenitis: M-A-B-I-C_**

- **M**umps / Mikulicz's syndrome
- **A**utoimmune (Sjögren's syndrome)
- **B**acterial (`Staphylococcus aureus`)
- **I**atrogenic (Drugs, radiation, postoperative)
- **C**alculi (`Sialolithiasis`)

### Morphologic Features

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of sialadenitis from duct obstruction to bacterial ascent and subsequent glandular inflammation

**Gross Pathology**

- **General:** The affected `salivary gland is swollen, and its expansion is restricted by the surrounding `fibrous capsule.
- **Acute Stage:** Associated with local redness, pain, tenderness, and `purulent ductal discharge.
- **Mumps:** Bilateral in 70% of cases. The glands are enlarged, possess a doughy consistency, and appear moist, glistening, and reddish-brown on the cut section.
- **Chronic Stage:** The normal glandular architecture is replaced by a firm `fibrous swelling.

**Microscopic Pathology**

| Type of Sialadenitis                   | Key Microscopic Findings                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| :------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Acute Viral Sialadenitis (Mumps)**   | Marked by swelling and cytoplasmic vacuolation of the acinar epithelial cells, along with degenerative changes in the `ductal epithelium. The `interstitium is edematous, exhibits fibrinoid degeneration of collagen, and contains a dense infiltrate of `mononuclear cells ([[lymphocytes]], `plasma cells, and [[macrophages]]). [[Leukocyte Classification#Neutrophils\|Neutrophils]] and `necrotic debris may fill the `duct lumen, causing focal damage. |
| **Chronic and Recurrent Sialadenitis** | Characterized by an increase in `lymphoid tissue within the interstitium. There is progressive loss of `secretory tissue accompanied by replacement via [[fibrosis]].                                                                                                                                                                                                                                                                                                      |
| **Sjögren's Syndrome**                 | The earliest sign is periductal and perivascular lymphocytic infiltration. The infiltrate eventually becomes extensive, forming `lymphoid follicles with `germinal centers. Ductal lining epithelial cells show hyperplasia leading to duct obstruction. Later stages show acinar atrophy, `fibrosis`, `hyalinization, and replacement of parenchyma with fat.                                                                                                 |

### Clinical Features and Complications

- **Presentation:** Patients typically present with pain, localized swelling, and tenderness over the affected gland. Mumps parotitis is bilateral in the vast majority of cases, whereas bacterial infections associated with `sialolithiasis` are usually unilateral.
- **Biochemical Markers:** `Serum amylase is characteristically elevated due to salivary gland or `pancreatic involvement.
- **Complications:** Patients with `Sjögren's syndrome`, displaying intense lymphoid infiltrates in the salivary glands, are at a markedly high risk for the development of [[Cutaneous B-Cell Lymphomas|B-cell lymphomas]].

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
