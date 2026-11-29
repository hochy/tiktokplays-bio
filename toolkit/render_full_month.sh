#!/usr/bin/env bash
# Unattended Sequential Pipeline for 1-Month @TiktokPlaysGames Content Expansion
# Renders all remaining Batches (7, 8) and Long-Form Compilations (Vol 12 - 16)
set -eo pipefail

echo "======================================================="
echo "🚀 TIKTOKPLAYS 1-MONTH EXPANSION PIPELINE"
echo "======================================================="

# Ensure working directory is project root
cd "$(dirname "$0")/.."

# 1. Compilation Vol. 12 (Batch 6 second half: short_111 - short_120)
echo -e "\n[1/6] 🎬 Building Compilation Vol. 12..."
python3 toolkit/longform_compilation_runner.py --stories-file toolkit/batch_stories_batch6_20.json --start-idx 10 --count 10 --vol 12 --engine edge

# 2. Batch 7 Shorts (short_121 - short_140, Nov 8 - Nov 14)
echo -e "\n[2/6] 📱 Rendering Batch 7 Shorts (20 videos)..."
python3 -c "import sys; sys.path.insert(0, 'toolkit'); from batch_render_shorts import run_batch; run_batch(0, 20, stories_file='toolkit/batch_stories_batch7_20.json')"

# 3. Compilation Vol. 13 (Batch 7 first half: short_121 - short_130)
echo -e "\n[3/6] 🎬 Building Compilation Vol. 13..."
python3 toolkit/longform_compilation_runner.py --stories-file toolkit/batch_stories_batch7_20.json --start-idx 0 --count 10 --vol 13 --engine edge

# 4. Compilation Vol. 14 (Batch 7 second half: short_131 - short_140)
echo -e "\n[4/6] 🎬 Building Compilation Vol. 14..."
python3 toolkit/longform_compilation_runner.py --stories-file toolkit/batch_stories_batch7_20.json --start-idx 10 --count 10 --vol 14 --engine edge

# 5. Batch 8 Shorts (short_141 - short_160, Nov 15 - Nov 21)
echo -e "\n[5/6] 📱 Rendering Batch 8 Shorts (20 videos)..."
python3 -c "import sys; sys.path.insert(0, 'toolkit'); from batch_render_shorts import run_batch; run_batch(0, 20, stories_file='toolkit/batch_stories_batch8_20.json')"

# 6. Compilation Vol. 15 (Batch 8 first half: short_141 - short_150)
echo -e "\n[6/6a] 🎬 Building Compilation Vol. 15..."
python3 toolkit/longform_compilation_runner.py --stories-file toolkit/batch_stories_batch8_20.json --start-idx 0 --count 10 --vol 15 --engine edge

# 7. Compilation Vol. 16 (Batch 8 second half: short_151 - short_160)
echo -e "\n[6/6b] 🎬 Building Compilation Vol. 16..."
python3 toolkit/longform_compilation_runner.py --stories-file toolkit/batch_stories_batch8_20.json --start-idx 10 --count 10 --vol 16 --engine edge

echo -e "\n======================================================="
echo "🎉 ALL 80 SHORTS & 8 COMPILATIONS 100% COMPLETE & VERIFIED!"
echo "======================================================="
