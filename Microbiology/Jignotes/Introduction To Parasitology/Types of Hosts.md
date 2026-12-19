---
status: pending
tags: []
subject: Microbiology
topic: Introduction To Parasitology
up: 257
---

# Types of Hosts

### Types of Hosts in Parasitology

A host is defined as an organism which harbors a parasite and provides it with nourishment and shelter. In the field of medical parasitology, hosts are classified into various types based on their specific role in the [[Ascariasis#Life Cycle|life cycle]] of the parasite.

#### 1. [[Life cycle of Parasites|Definitive Host]]
* **Definition**: The host in which the adult parasites live and replicate sexually.
* **Function**: Sexual reproduction of the parasite strictly occurs within this host. A definitive host can be human or nonhuman.
* **Examples**: The female *Anopheles* mosquito acts as the definitive host for the malaria parasite (*[[Plasmodium]]*).

#### 2. Intermediate Host
* **Definition**: The host in which the parasite undergoes asexual multiplication or harbors the developing larval stages.
* **Function**: Asexual reproduction occurs strictly in the intermediate host.
* **Examples**: Humans act as the intermediate host in the life cycle of the malaria parasite.

#### 3. Reservoir Host
* **Definition**: A host that harbors the parasite and serves as a continuous and important source of infection to other susceptible hosts.
* **Examples**: The dog acts as the reservoir host for cystic echinococcosis.

#### 4. Paratenic Host (Transport Host)
* **Definition**: A host in which the parasite lives but *cannot* develop further.
* **Function**: It is not essential for the completion of the parasite's life cycle; it primarily functions as a transport or carrier host.
* **Examples**: 
  * The fresh water prawn acts as a paratenic host for *Angiostrongylus cantonensis*.
  * Large suitable fish act as a paratenic host for the plerocercoid larva of *[[Diphyllobothrium latum]]*.

#### 5. Amplifier Host
* **Definition**: The host in which the parasite lives and multiplies exponentially. 

### Summary of Host Types

| Host Classification | Key Characteristic | Common Example |
| :--- | :--- | :--- |
| **Definitive host** | Harbors adult parasite / Site of sexual reproduction | *Anopheles* mosquito in [[malaria]] |
| **Intermediate host** | Harbors larval stage / Site of asexual multiplication | Humans in malaria |
| **Reservoir host** | Maintains parasite population / Source of infection | Dogs in cystic echinococcosis |
| **Paratenic host** | Temporary refuge / No parasitic development occurs | Fresh water prawn for *Angiostrongylus cantonensis* |
| **Amplifier host** | Site of exponential parasitic multiplication | Dependent on specific parasitic infection |

> [!warning] Diagram Alert
> flowchart showing the life cycle of a parasite illustrating the transfer between a definitive host, intermediate host, reservoir host, and paratenic host

### Mnemonic
To easily remember the different types of hosts, use the mnemonic **"DIRPA"**:
* **D** - **D**efinitive host
* **I** - **I**ntermediate host
* **R** - **R**eservoir host
* **P** - **P**aratenic host
* **A** - **A**mplifier host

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
