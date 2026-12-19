---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Viral Disease
up: 189
---
# Inclusion Bodies and Viruses producing them

### **Definition and Characteristics**
[[Pathogenesis of Viral Infections#Inclusion Bodies|Inclusion bodies]] are aggregates of virions, viral proteins, or other products of viral replication that form inside the host cell during a viral infection. 
*   They confer an altered staining property to the infected host cells, allowing them to be visualized under a light microscope.
*   They possess characteristic sizes, shapes, locations, and staining properties (usually *eosinophilic* or *basophilic*, appearing as acidophilic or basic masses). 
*   Demonstration of these bodies is a cornerstone in the histopathological diagnosis of specific viral diseases.

> [!warning] Diagram Alert
> Schematic diagram showing a typical host cell with distinct intracytoplasmic and intranuclear viral inclusion bodies

---

### **Role in Laboratory Diagnosis**
The unique morphologic presentation of inclusion bodies enables the presumptive or definitive diagnosis of various viral infections. By examining tissue biopsies, smears, or cell cultures using histological stains (such as [[Hematoxylin and Eosin stain|H&E stain]], Giemsa stain, or Sellers stain), pathologists can identify the specific virus based on the cellular location and appearance of the inclusion body.

---

### **Classification of Inclusion Bodies Based on Location**

Viral inclusions can be divided into three primary categories depending on where viral assembly and replication primarily occur within the host cell.

#### **1. Intranuclear Inclusion Bodies**
These inclusions are located entirely within the nucleus of the host cell. They are most commonly associated with Oncogenic DNA Virus (which typically replicate in the nucleus), with a few exceptions.

*   **[[Herpes simplex virus]] (HSV-1 and HSV-2) & [[Varicella-zoster virus]] (VZV):** Produce eosinophilic intranuclear inclusions known as **Cowdry type A bodies** (also referred to as **Lipschutz bodies** in HSV). These are often seen in multinucleated giant cells on a [[Tzanck smear]].
*   **[[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]] (CMV):** Produces prominent, large, basophilic central intranuclear inclusions with a clear halo, giving a characteristic **Owl's eye appearance**.
*   **Yellow fever virus:** Produces acidophilic intranuclear inclusions inside infected [[Bilirubin Metabolism|hepatocytes]] known as **Torres bodies**. (Note: The virus also causes apoptotic cells known as Councilman bodies, but the specific viral inclusions are Torres bodies).
*   **[[Adenovirus]]:** Produces basophilic intranuclear inclusion bodies often described as having a crystalline or "grape-like" clustering appearance.
*   **[[Parvovirus infection|Parvovirus B19]]:** Produces distinct intranuclear inclusions inside [[Iron|erythroid precursor cells]].

#### **2. Intracytoplasmic Inclusion Bodies**
These inclusions are located entirely within the cytoplasm of the host cell. They are most commonly associated with RNA viruses and specific large DNA viruses (like [[Poxviruses]]) that replicate exclusively in the cytoplasm.

*   **[[Rabies virus]]:** Produces **Negri bodies**, which are sharply demarcated, spherical to oval, eosinophilic intracytoplasmic inclusions containing basophilic inner granules. They are pathognomonic for rabies and are most commonly found in the Purkinje cells of the cerebellum and the pyramidal neurons of the hippocampus.
*   **Poxviruses (Variola/Smallpox and Vaccinia):** Produce eosinophilic intracytoplasmic inclusions known as **Guarneri bodies**. Smaller elementary bodies known as **Paschen bodies** may also be seen.
*   **[[Molluscum Contagiosum|Molluscum contagiosum virus]] (a Poxvirus):** Produces large, eosinophilic, cytoplasmic inclusions called **Molluscum bodies** (or Henderson-Paterson bodies) in the epithelial cells of the epidermis.

#### **3. Both Intranuclear and Intracytoplasmic Inclusion Bodies**
Certain viruses can produce inclusion bodies in both cellular compartments simultaneously.

*   **[[Measles virus]] (Morbillivirus):** Produces multinucleated giant cells called **Warthin-Finkeldey cells** which uniquely contain both intranuclear and intracytoplasmic eosinophilic inclusion bodies. 
*   **Cytomegalovirus (CMV):** In addition to the classic "Owl's eye" intranuclear inclusions, CMV also produces granular, perinuclear cytoplasmic inclusions (especially notable in epithelial cells sloughed into the urine).

---

### **Summary Table of Viral Inclusion Bodies**

| Virus | Location of Inclusion | Name/Appearance of Inclusion Body | Affected Cells/Tissue |
| :--- | :--- | :--- | :--- |
| **Rabies virus** | Intracytoplasmic | **Negri bodies** | Pyramidal neurons (hippocampus), Purkinje cells |
| **Poxvirus (Variola/Vaccinia)** | Intracytoplasmic | **Guarneri bodies** / **Paschen bodies** | Epidermal cells / Skin lesions |
| **Molluscum contagiosum virus** | Intracytoplasmic | **Molluscum bodies** | Squamous epithelial cells |
| **Herpes simplex virus** | Intranuclear | **Cowdry type A bodies** / **Lipschutz bodies** | Squamous epithelium, Neurons |
| **Varicella-zoster virus** | Intranuclear | **Cowdry type A bodies** | Epithelial cells, Neurons |
| **Yellow fever virus** | Intranuclear | **Torres bodies** | Hepatocytes |
| **Adenovirus** | Intranuclear | Basophilic inclusions | Respiratory/GI epithelial cells |
| **Cytomegalovirus** | Both (Mainly Intranuclear) | **Owl's eye inclusions** | Glandular tissue, Endothelium, Renal tubules |
| **Measles virus** | Both | **Warthin-Finkeldey cells** | Lymphoid tissue, Respiratory epithelium |

---

### **Mnemonics**

**To remember Intracytoplasmic Inclusions:**
*"**P**ox and **R**abies stay in the **C**ytoplasm"*
*   **P**oxviruses (**Guarneri bodies**, **Molluscum bodies**)
*   **R**abies virus (**Negri bodies**)
*   **C**ytoplasm

**To remember Intranuclear Inclusions:**
*"**H**erpes **A**nd **Y**ellow fever hide in the **N**ucleus"*
*   **H**erpesviruses (HSV, VZV -> **Cowdry type A bodies**)
*   **A**denovirus
*   **Y**ellow fever virus (**Torres bodies**)
*   **N**ucleus

**To remember viruses with BOTH types of inclusions:**
*"**M**easles and **C**MV are **M**aximally **C**razy (Both)"*
*   **M**easles (**Warthin-Finkeldey cells**)
*   **C**MV (**Owl's eye inclusions** + cytoplasmic granules)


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
