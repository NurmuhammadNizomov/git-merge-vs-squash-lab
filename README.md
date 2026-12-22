# git-merge-vs-squash-lab

GitHub Pull Request'larni **Create a merge commit** (`git merge`) va **Squash and merge** usullarida birlashtirganda `main` branch tarixi qanday ko'rinishini solishtiruvchi o'quv repozitoriy.

## Nimalar qilindi?

1. `main` branch'da 2 ta bazaviy commit yaratildi (`7c14c57`, `6b891a6`).
2. **1-ssenariy (Oddiy Merge PR — [#1](https://github.com/NurmuhammadNizomov/git-merge-vs-squash-lab/pull/1)):** `feature/login-merge` branch'da 2 ta commit yozilib, **Create a merge commit** bilan `main`'ga qo'shildi. Natijada branch ichidagi barcha commitlar alohida saqlanib qoldi va ustiga merge commit (`03e0d75`) tushdi.
3. **2-ssenariy (Squash and Merge PR — [#2](https://github.com/NurmuhammadNizomov/git-merge-vs-squash-lab/pull/2)):** `feature/profile-squash` branch'da 3 ta mayda commit (`wip: start profile page`, `fix: typo in header`, `feat(profile): finish avatar upload`) yozilib, **Squash and merge** bilan `main`'ga qo'shildi. Natijada 3 ta commit tarixda bitta toza commit (`e67700e`) ga yig'ildi.

## Qaysi commit qayerdan keldi?

| Tartib / Hash | Commit xabari | Qayerdan keldi? | Merge turi / Izoh |
| --- | --- | --- | --- |
| `7c14c57` | `chore: initial project setup` | `main` (to'g'ridan-to'g'ri) | Bazaviy 1-commit |
| `6b891a6` | `feat(app): add base greeting` | `main` (to'g'ridan-to'g'ri) | Bazaviy 2-commit |
| `29e55b1` | `feat(login): add login form` | `feature/login-merge` | PR #1 orqali alohida saqlanib qolgan |
| `7eac335` | `fix(login): validate empty email` | `feature/login-merge` | PR #1 orqali alohida saqlanib qolgan |
| `03e0d75` | `chore(merge): merge PR #1 feature/login-merge into main` | GitHub PR #1 | **Create a merge commit** natijasi (2 ta ota commitga ega) |
| `e67700e` | `feat(profile): add profile page and avatar upload` | `feature/profile-squash` (`a1700ab`, `4044e87`, `76ee580`) | **Squash and merge** (PR #2) — 3 ta commit bittaga yig'ilgan |

## `git log --graph --oneline --decorate --all` ko'rinishi (PR'lardan keyingi holat)

```text
* e67700e (HEAD -> main, origin/main) feat(profile): add profile page and avatar upload
*   03e0d75 chore(merge): merge PR #1 feature/login-merge into main
|\  
| * 7eac335 fix(login): validate empty email
| * 29e55b1 feat(login): add login form
|/  
* 6b891a6 feat(app): add base greeting
* 7c14c57 chore: initial project setup
```

## Qaysi usulda commit xabarlari alohida qoldi, qaysisida yig'ildi?

- **Alohida qoldi (`Create a merge commit` — PR #1):** `feat(login): add login form` va `fix(login): validate empty email` commitlari o'z asl hash va xabari bilan `main` grafida saqlanib qoldi (`|\` shoxchasi ko'rinadi).
- **Bitta commitga yig'ildi (`Squash and merge` — PR #2):** `wip: start profile page`, `fix: typo in header`, `feat(profile): finish avatar upload` xabarlari `main` tarixida yashirildi va bitta `feat(profile): add profile page and avatar upload` (`e67700e`) commitiga jamlandi.

## O'zingiz tekshirib ko'rish uchun 3 ta terminal buyrug'i

```bash
# 1. Merge va Squash farqini grafik ko'rinishda solishtirish
git log --graph --oneline --decorate --all

# 2. Faqat main'dagi birinchi-ota (first-parent) tarixini ko'rish
git log --first-parent --oneline

# 3. PR #1 merge commit (2 ota) va PR #2 squash commit (1 ota) tarkibini tekshirish
git show --stat 03e0d75 e67700e
```
