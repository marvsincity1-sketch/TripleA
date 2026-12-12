#!/bin/bash
cd -- "$(dirname -- "$0")" || exit 1
actualiser() {
    python3 monitor.py
}
surveiller() {
    local intervalle="$1"
    echo "Surveillance active : ${intervalle}s. Ctrl+C pour arreter."
    (
        trap 'echo; exit 0' INT
        while true; do
            actualiser || exit 1
            sleep "$intervalle"
        done
    )
    echo "Surveillance terminee."
}
while true; do
    echo
    echo "===== TRIPLE A - CENTRE DE CONTROLE ====="
    echo "1 - Actualisation unique"
    echo "2 - Surveillance intensive 5s"
    echo "3 - Surveillance rapide 10s"
    echo "4 - Surveillance normale 30s"
    echo "5 - Surveillance legere 60s"
    echo "6 - Intervalle personnalise"
    echo "7 - Ouvrir le dashboard"
    echo "8 - Derniere generation HTML"
    echo "Q - Quitter"
    read -rp "Votre choix : " choix || exit 0
    case "$choix" in
        1) actualiser ;;
        2) surveiller 5 ;;
        3) surveiller 10 ;;
        4) surveiller 30 ;;
        5) surveiller 60 ;;
        6)
            read -rp "Intervalle en secondes : " secondes || exit 0
            if [[ "$secondes" =~ ^[1-9][0-9]{0,3}$ ]]; then
                surveiller "$secondes"
            else
                echo "Intervalle invalide."
            fi
            ;;
        7)
            if [[ -f index.html ]]; then
                xdg-open index.html > browser.log 2>&1 &
            else
                echo "Generer le dashboard avec l'option 1."
            fi
            ;;
        8) stat -c "Derniere generation : %y" index.html ;;
        q|Q) exit 0 ;;
        *) echo "Choix invalide." ;;
    esac
done
